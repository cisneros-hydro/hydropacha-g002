"""Cada prueba reproduce una cifra impresa en la guía G002 (tolerancia: el redondeo publicado)."""
import numpy as np
import pytest
from pytest import approx

from aforo import calidad as c, continuo as k, dilucion as s, directos as d, estructuras as e, velocidad as v

X, D, V = [0, .5, 1.5, 2.5, 3.5, 4], [0, .30, .50, .45, .25, 0], [0, .30, .55, .50, .25, 0]


def test_1_1_unidades():
    assert c.convertir(2, "L/s", "m3/dia") == approx(172.8) and c.convertir(.35, "m3/s", "m3/h") * 6 == approx(7560)


def test_1_4_vadeo():
    assert c.vadeo(.7, 1.5) == "no entrar" and c.vadeo(.41, 1.2).startswith("vadeable") and c.vadeo(.43, 1.2).startswith("solo")
    assert c.vadeo(1, 1, limite=5) == "no entrar"


def test_2_1_volumetrico():
    r = d.volumetrico(20, [9.8, 10.2, 10.0])
    assert r["Q_Ls"] == approx(2) and r["u_pct"] == approx(2.2, abs=.05)
    with pytest.warns(UserWarning):
        d.volumetrico(20, [2])


def test_2_2_flotador():
    assert d.flotador(20, [25], 1.2)["Q"] == approx(.768) and d.flotador(20, [25], 1.2, .85)["Q"] == approx(.816)
    a = d.calibrar_alfa(1.71, 2.45)
    assert a == approx(.70, abs=.005) and .85 / a - 1 == approx(.22, abs=.005)


def test_2_3_diferencial():
    r = d.diferencial(38, 46)
    assert (r["aporte"], round(r["u_abs"], 1), round(r["u_pct"], 1)) == (8, 3.0, 37.3)


def test_3_1_verticales():
    assert [v.verticales_minimas(b) for b in (.4, 3, 12)] == [15, 20, 22]


def test_3_2_molinete():
    assert v.molinete(60, 40, .2603, .003) == approx(.393, abs=.0005) and v.media_vertical(v02=.92, v08=.58) == approx(.75)
    assert v.media_vertical(sup=1, v02=1, v06=1, v08=1, fondo=1) == 1 and v.media_vertical(v02=1, v06=1, v08=1) == 1
    with pytest.raises(ValueError):
        v.media_vertical(v02=1)


def test_3_3_secciones():
    a, b = v.seccion_central(X, D, V), v.seccion_media(X, D, V)
    assert a.q.sum() == approx(.614, abs=.0005) and b.q.sum() == approx(.570, abs=.0005)
    assert list(a.q[1:5].round(3)) == [.068, .275, .225, .047] and a.pct[2] == approx(45, abs=.5)
    with pytest.raises(ValueError):
        v.seccion_central([0, 2, 1], [0, 1, 0], [0, 1, 0])


def test_3_3_la_leche():
    t = k.leer("la_leche")
    p = 100 * t.q_m3s / t.q_m3s.sum()
    assert t.q_m3s.sum() == approx(3.002) and list(p.round(1)) == [7.9, 9.4, 5.8, 18.2, 20.7, 19.2, 18.9] and len(v.revisar_franjas(p)) == 4


def test_3_5_adcp():
    r = v.adcp([24.6, 25.4, 24.9, 25.1], [190] * 4)
    assert r["Q"] == approx(25) and r["exposicion_s"] == 760 and r["cumple"] and not v.adcp([1, 1, 1], [300] * 3)["cumple"]


def test_4_1_sal():
    t = k.leer("sal")
    assert s.subita(1, .5, t.ce_uScm, 10)["Q_Ls"] == approx(250)
    with pytest.warns(UserWarning):
        assert s.subita(1, .5, t.ce_uScm[:9], 10, ce_base=120)["Q_Ls"] > 250
    assert s.calibrar_k([0, 100, 200], [120, 320, 520]) == approx(.5)


def test_4_2_constante():
    assert s.constante(.02, 1e5, 24, 4) == approx(100, abs=.05)
    c2 = (.04 * 1e5 + 100 * 4) / 100.04
    assert s.constante(.04, 1e5, c2, 4) == approx(100)


@pytest.mark.filterwarnings("ignore")
def test_5_1_triangular():
    h = np.array([5, 8, 10, 12, 15, 20, 25, 30]) / 100
    assert list((1000 * e.triangular_90(h)).round(1)) == [.8, 2.5, 4.4, 6.9, 12.1, 24.7, 43.0, 67.8]
    assert e.triangular_90(.3) / e.triangular_90(.15) == approx(5.7, abs=.1)


def test_5_2_rectangulares():
    assert e.rectangular(1, .5, .2) == approx(.169, abs=.0005) and 1000 * e.cipolletti(.6, .15) == approx(64.8, abs=.05)
    assert e.francis(.6, .15) == approx(1.84 * (.6 - .03) * .15**1.5, rel=.002)
    with pytest.warns(UserWarning):
        e.cipolletti(.6, .25)


def test_5_3_parshall():
    assert [round(x, 3) for w in ("6 in", "9 in", "1 ft", "2 ft") for x in e.coeficientes_parshall(w)] == [.381, 1.58, .535, 1.53, .705, 1.55, 1.429, 1.55]
    assert e.parshall("1 ft", .30, .18) == approx(.109, abs=.0005)
    with pytest.warns(UserWarning):
        e.parshall("1 ft", .40, .32)


def test_5_4_orificio_y_chorro():
    assert 1000 * e.orificio(.05, .5) == approx(3.75, abs=.005) and 1000 * e.chorro(.1, .5, .3) == approx(15.9, abs=.05)


def test_6_1_superficial():
    r = k.superficial([.8, 1.6, 2.0, 1.5, .7], [.4, .8, 1.0, .7, .3], 2)
    assert r["Q"] == approx(7.8, abs=.05) and (round(r["Q_min"], 1), round(r["Q_max"], 1)) == (6.6, 8.9)


def test_6_2_manning():
    assert [round(k.manning(2, 4.5, .01, n), 2) for n in (.03, .04, .05)] == [3.88, 2.91, 2.33]


def test_6_3_curva():
    assert k.CurvaGasto(5, .1, 1.6).caudal(.6) == approx(1.65, abs=.005)
    q = [round(k.CurvaGasto(f.a, f.h0, f.b).caudal(.5), 1) for f in k.leer("chosica").itertuples()]
    assert q == [29.0, 24.6, 17.7, 29.2, 22.7]
    h = np.linspace(.2, .9, 9)
    a = k.CurvaGasto.ajustar(h, 5 * (h - .1) ** 1.6)
    assert (a.a, a.h0, a.b) == (approx(5, rel=.01), approx(.1, abs=.003), approx(1.6, abs=.02))
    with pytest.warns(UserWarning):
        a.caudal(2)


def test_6_4_incertidumbre():
    assert c.combinar(3, 5) == approx(5.8, abs=.05) and c.combinar(1, 5) == approx(5.1, abs=.05) and c.combinar(3, 3) == approx(4.2, abs=.05)
    assert c.calificar(c.combinar(1, 2)) == "buena" and c.calificar(5.8) == "regular"
    assert c.informar(.614, 5.83) == "Q = 0.61 ± 0.07 m³/s (k = 2)"


def test_ejercicios():
    assert d.flotador(25, [31.25], 2.4)["Q"] == approx(1.54, abs=.005)
    assert v.seccion_central([0, 1, 2, 3, 4], [0, .4, .6, .5, 0], [0, .4, .7, .5, 0]).q.sum() == approx(.830)
    assert 1e6 * .5 / (.48 * 5200) == approx(200, abs=.5) and e.triangular_90(.12) * 1000 == approx(6.93, abs=.005)
    assert e.parshall("1 ft", .45, .27) == approx(.205, abs=.0005) and k.manning(3.2, 6, .008, .045) == approx(4.18, abs=.005)
    assert k.CurvaGasto(8, .05, 1.7).caudal(.55) == approx(2.46, abs=.005)

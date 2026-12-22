"""Gráficos de la guía. Cada función devuelve los ejes para que puedas ajustarlos o guardarlos."""
from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np

from . import calidad, continuo, estructuras, velocidad

AZUL, VERDE, ROJO, GRIS, CLARO, OCRE = "#102B3A", "#167C80", "#B5452B", "#A7B3B0", "#AAD3D6", "#C99A2E"


def estilo() -> None:
    """Aplica el estilo de HydroPacha a los gráficos de la sesión."""
    plt.rcParams.update({"figure.figsize": (9, 3.8), "figure.dpi": 100, "axes.spines.top": False, "axes.spines.right": False,
                         "axes.edgecolor": AZUL, "axes.titleweight": "bold", "axes.titlelocation": "left", "axes.titlesize": 11,
                         "axes.axisbelow": True, "grid.color": "#E3E7E5", "legend.frameon": False, "figure.constrained_layout.use": True})


def vadeo(profundidad=None, velocidad_=None, ax=None):
    """Ficha 1.4."""
    ax = ax or plt.subplots(figsize=(6, 3.8))[1]
    v = np.linspace(.3, 3, 200)
    ax.fill_between(v, .93 / v, 1.4, color="#F3D3CB"); ax.fill_between(v, .5 / v, .93 / v, color="#F6E9CC"); ax.fill_between(v, 0, .5 / v, color="#DDEFEC")
    for t, x, y in (("no entrar", 2.2, .9), ("solo expertos", 1.35, .5), ("vadeable con equipo", .75, .22)):
        ax.text(x, y, t, ha="center", fontsize=9)
    if profundidad is not None:
        ax.plot(velocidad_, profundidad, "o", color=ROJO); ax.annotate(f"d·v = {profundidad*velocidad_:.2f}", (velocidad_, profundidad), xytext=(8, 4), textcoords="offset points", color=ROJO)
    ax.set(xlim=(.3, 3), ylim=(0, 1.2), xlabel="Velocidad (m/s)", ylabel="Profundidad (m)", title="Regla de vadeo d·v")
    return ax


def seccion(x, d, v, ax=None):
    """Ficha 3.3. Fondo del cauce y porcentaje de caudal de cada vertical."""
    ax = ax or plt.subplots(figsize=(8, 3.2))[1]
    t = velocidad.seccion_central(x, d, v)
    ax.fill_between(t["x"], 0, -t["d"], color=CLARO); ax.plot(t["x"], -t["d"], color=AZUL, lw=2)
    for _, f in t[t["d"] > 0].iterrows():
        ax.plot([f["x"]] * 2, [0, -f["d"]], color=GRIS, lw=1); ax.text(f["x"], .02, f"{f['pct']:.0f} %", ha="center", color=ROJO if f["pct"] > 10 else VERDE, fontsize=9)
    ax.set(xlabel="Distancia (m)", ylabel="Profundidad (m)", ylim=(-1.15 * t["d"].max(), .1 * t["d"].max() + .03), title=f"Q = {t['q'].sum():.3f} m³/s (sección central)")
    return ax


def nube_sal(t, ce, base, ax=None):
    """Ficha 4.1."""
    ax = ax or plt.subplots(figsize=(7, 3.2))[1]
    ax.fill_between(t, base, ce, color=CLARO); ax.plot(t, ce, "o-", color=VERDE, ms=4); ax.axhline(base, color=ROJO, ls="--", label="línea base")
    ax.set(xlabel="Tiempo (s)", ylabel="CE (µS/cm)", title="Paso de la nube de sal"); ax.legend()
    return ax


def vertederos(ax=None):
    """Fichas 5.1 y 5.2. Por qué la V es mejor para caudales pequeños."""
    ax = ax or plt.subplots(figsize=(7, 3.6))[1]
    h = np.linspace(.06, .20, 60)
    ax.plot(100 * h, 1000 * estructuras.triangular_90(h), color=VERDE, lw=2, label="triangular de 90°"); ax.plot(100 * h, 1000 * estructuras.cipolletti(.6, h), color=OCRE, lw=2, label="Cipolletti, L = 0,60 m")
    ax.set(xlabel="Carga h (cm)", ylabel="Q (L/s)", title="Curvas de descarga"); ax.grid(); ax.legend()
    return ax


def curva_gasto(h, q, curva, ax=None):
    """Ficha 6.3."""
    ax = ax or plt.subplots(figsize=(6, 3.8))[1]
    y = np.linspace(curva.h0, np.max(h) * 1.1, 100)
    ax.plot(curva.caudal(y), y, color=VERDE, lw=2); ax.plot(q, h, "o", color=ROJO)
    ax.set(xlabel="Caudal (m³/s)", ylabel="Nivel h (m)", title=f"Q = {curva.a:.2f}·(h − {curva.h0:.2f})^{curva.b:.2f} · R² = {curva.r2:.4f}"); ax.grid()
    return ax


def chosica(h_max=0.6, ax=None):
    """Ficha 6.3. La misma estación en cinco periodos."""
    ax = ax or plt.subplots(figsize=(7, 3.8))[1]
    for (_, f), c in zip(continuo.leer("chosica").iterrows(), (GRIS, VERDE, ROJO, AZUL, OCRE)):
        h = np.linspace(f["h0"], h_max, 80); ax.plot(f["a"] * (h - f["h0"]) ** f["b"], h, color=c, lw=2, label=f["periodo"])
    ax.axhline(.5, color=GRIS, ls=":"); ax.set(xlabel="Caudal (m³/s)", ylabel="Nivel h (m)", title="Chosica, río Rímac"); ax.grid(); ax.legend()
    return ax

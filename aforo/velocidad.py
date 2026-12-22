"""Unidad 3 · Velocidad y área."""
from __future__ import annotations

import numpy as np
import pandas as pd


def molinete(vueltas, tiempo_s, a: float, b: float):
    """Ficha 3.2. v = a·n + b, con n en vueltas por segundo; a y b, del certificado del equipo."""
    return a * np.asarray(vueltas, float) / tiempo_s + b


def media_vertical(**v) -> float:
    """Ficha 3.2. Velocidad media con 1, 2, 3 o 5 puntos: v02, v06, v08, sup y fondo."""
    k = frozenset(v)
    if k == {"v06"}:
        return v["v06"]
    if k == {"v02", "v08"}:
        return (v["v02"] + v["v08"]) / 2
    if k == {"v02", "v06", "v08"}:
        return (v["v02"] + 2 * v["v06"] + v["v08"]) / 4
    if k == {"sup", "v02", "v06", "v08", "fondo"}:
        return (v["sup"] + 3 * v["v02"] + 3 * v["v06"] + 2 * v["v08"] + v["fondo"]) / 10
    raise ValueError("Usa v06; v02 y v08; v02, v06 y v08; o sup, v02, v06, v08 y fondo.")


def verticales_minimas(ancho_m: float) -> int:
    """Ficha 3.1. Criterio de la ISO 748:2021."""
    return 15 if ancho_m < 0.5 else 20 if ancho_m <= 5 else 22


def _abc(x, d, v):
    x, d, v = (np.asarray(k, float) for k in (x, d, v))
    if not len(x) == len(d) == len(v):
        raise ValueError("Distancia, profundidad y velocidad deben tener igual longitud.")
    if (np.diff(x) <= 0).any():
        raise ValueError("Las distancias deben ir en orden creciente, de orilla a orilla.")
    return x, d, v


def seccion_central(x, d, v) -> pd.DataFrame:
    """Ficha 3.3. Franja centrada en cada vertical. Incluye las orillas en ``x`` con d = 0 y v = 0."""
    x, d, v = _abc(x, d, v)
    b = np.r_[x[1] - x[0], x[2:] - x[:-2], x[-1] - x[-2]] / 2
    q = v * d * b
    return pd.DataFrame({"x": x, "ancho": b, "d": d, "v": v, "q": q, "pct": 100 * q / q.sum()})


def seccion_media(x, d, v) -> pd.DataFrame:
    """Ficha 3.3. Franja entre cada par de verticales."""
    x, d, v = _abc(x, d, v)
    q = (v[1:] + v[:-1]) / 2 * (d[1:] + d[:-1]) / 2 * np.diff(x)
    return pd.DataFrame({"desde": x[:-1], "hasta": x[1:], "q": q, "pct": 100 * q / q.sum()})


def revisar_franjas(pct, limite: float = 10.0) -> list[int]:
    """Ficha 3.1. Posiciones de las franjas que llevan más del límite (10 %): ahí faltan verticales."""
    return [int(i) for i in np.flatnonzero(np.asarray(pct) > limite)]


def adcp(caudales, segundos) -> dict:
    """Ficha 3.5. Promedio de cruces y control: número par y 720 s de exposición total."""
    q = np.asarray(caudales, float)
    t = float(np.sum(segundos))
    return {"Q": round(float(q.mean()), 4), "cv_pct": round(float(100 * q.std(ddof=1) / q.mean()), 2), "exposicion_s": t, "cumple": bool(len(q) % 2 == 0 and t >= 720)}

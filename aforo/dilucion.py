"""Unidad 4 · Dilución con trazadores."""
from __future__ import annotations

import warnings

import numpy as np


def subita(masa_kg: float, k: float, ce, dt_s: float, ce_base: float | None = None) -> dict:
    """Ficha 4.1. Q = M / [k·Σ(CE − CEb)·Δt], en L/s.

    k va en (mg/L)/(µS/cm) y se calibra con agua del mismo río. Si no das ``ce_base``,
    se toma la recta entre la primera y la última lectura.
    """
    ce = np.asarray(ce, float)
    base = np.linspace(ce[0], ce[-1], len(ce)) if ce_base is None else ce_base
    d = ce - base
    if d[-1] > 0.05 * d.max():
        warnings.warn("La curva no volvió a la línea base: cortar la cola sobrestima el caudal.")
    area = float(d.sum() * dt_s)
    return {"area_uScm_s": area, "Q_Ls": masa_kg * 1e6 / (k * area)}


def calibrar_k(concentracion_mgL, ce_uScm) -> float:
    """Pendiente de concentración contra CE: el k de la ficha 4.1."""
    return float(np.polyfit(np.asarray(ce_uScm, float), np.asarray(concentracion_mgL, float), 1)[0])


def constante(q, c1: float, c2: float, cb: float) -> float:
    """Ficha 4.2. Q = q·(C1 − C2)/(C2 − Cb), en la unidad de q. C2 es la meseta."""
    if c2 <= cb:
        raise ValueError("La meseta C2 debe superar la concentración natural Cb.")
    return q * (c1 - c2) / (c2 - cb)

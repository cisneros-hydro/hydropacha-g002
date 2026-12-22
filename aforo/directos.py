"""Unidad 2 · Métodos directos."""
from __future__ import annotations

import warnings

import numpy as np

# Rangos publicados de α = v media / v superficial (ficha 2.2)
ALFA = {"rio_menos_2m": 0.80, "rio_mas_2m": 0.90, "canal_concreto": 0.90}  # Hauet et al. (2018), ±15 %


def volumetrico(volumen_L: float, tiempos_s, u_volumen: float = 1.0, error_s: float = 0.2) -> dict:
    """Ficha 2.1. Caudal en L/s e incertidumbre relativa (k = 1) por volumen y cronometraje."""
    t = float(np.mean(tiempos_s))
    if t < 10:
        warnings.warn(f"El llenado dura {t:.1f} s: con menos de 10 s conviene un recipiente mayor.")
    return {"tiempo_s": t, "Q_Ls": volumen_L / t, "u_pct": float(np.hypot(u_volumen, 100 * error_s / t))}


def flotador(longitud_m: float, tiempos_s, area_m2, alfa: float = 0.80, u_alfa: float = 0.15) -> dict:
    """Ficha 2.2. Q = α·(L/t)·A. ``area_m2`` puede ser una o varias secciones; se promedian."""
    t = float(np.mean(tiempos_s))
    if t < 20:
        warnings.warn(f"El recorrido dura {t:.1f} s: alarga el tramo hasta 20 s o más.")
    v = longitud_m / t
    q = alfa * v * float(np.mean(area_m2))
    return {"v_superficial": v, "Q": q, "Q_min": q * (1 - u_alfa), "Q_max": q * (1 + u_alfa)}


def calibrar_alfa(v_media: float, v_superficial: float) -> float:
    """Ficha 2.2. α de tu propio río, con un correntómetro como referencia."""
    return v_media / v_superficial


def diferencial(q_arriba: float, q_abajo: float, u_pct: float = 5.0) -> dict:
    """Ficha 2.3. Aporte difuso entre dos aforos y su incertidumbre, que la resta amplifica."""
    d, u = q_abajo - q_arriba, float(np.hypot(q_arriba, q_abajo)) * u_pct / 100
    return {"aporte": d, "u_abs": u, "u_pct": 100 * u / abs(d) if d else np.inf}

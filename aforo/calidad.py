"""Fichas 1.1, 1.4 y 6.4 · Unidades, seguridad e incertidumbre."""
from __future__ import annotations

import numpy as np

DE_M3S = {"m3/s": 1, "L/s": 1000, "m3/h": 3600, "m3/dia": 86400, "hm3/dia": 0.0864}


def convertir(valor, de: str, a: str):
    """Ficha 1.1. Convierte caudales entre m3/s, L/s, m3/h, m3/dia y hm3/dia."""
    return valor / DE_M3S[de] * DE_M3S[a]


def vadeo(profundidad_m: float, velocidad_ms: float, limite: float = 0.5) -> str:
    """Ficha 1.4. Regla d·v. El límite absoluto es 0,93 m²/s; 0,5 es el de esta guía para estudiantes.

    Es una ayuda, no un permiso: la decisión final es de quien está en el sitio.
    """
    p = profundidad_m * velocidad_ms
    return "no entrar" if p >= 0.93 else "solo expertos con equipo" if p >= min(limite, 0.93) else "vadeable con equipo de seguridad"


def combinar(*u_pct) -> float:
    """Ficha 6.4. Suma en cuadratura de incertidumbres relativas independientes (%)."""
    return float(np.sqrt(np.sum(np.square(u_pct))))


def calificar(u_pct: float) -> str:
    """Ficha 6.4. Escala del USGS (Turnipseed y Sauer, 2010)."""
    return "excelente" if u_pct <= 2 else "buena" if u_pct <= 5 else "regular" if u_pct <= 8 else "mala"


def informar(q: float, u_pct: float, k: int = 2, unidad: str = "m³/s") -> str:
    """Ficha 6.4. Texto del resultado, con los decimales que su incertidumbre permite."""
    u = q * k * u_pct / 100
    dec = max(0, -int(np.floor(np.log10(u)))) if u > 0 else 3
    return f"Q = {q:.{dec}f} ± {u:.{dec}f} {unidad} (k = {k})"

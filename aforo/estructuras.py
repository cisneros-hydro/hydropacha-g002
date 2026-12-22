"""Unidad 5 · Estructuras y tuberías. Cargas y longitudes en metros; caudal en m³/s."""
from __future__ import annotations

import warnings

import numpy as np

G, PIE = 9.81, 0.3048
# USBR (2001), tabla 8-6: Q = C·Ha^n en pies. Garganta: (C, n, sumergencia máxima en %)
_PARSHALL = {"3 in": (0.992, 1.55, 50), "6 in": (2.06, 1.58, 60), "9 in": (3.07, 1.53, 60), "1 ft": (3.95, 1.55, 70),
             "2 ft": (8.00, 1.55, 70), "3 ft": (12.0, 1.57, 70), "4 ft": (16.0, 1.58, 70)}


def _limites(malo, texto):
    if np.any(malo):
        warnings.warn(texto)


def triangular_90(h):
    """Ficha 5.1. Vertedero en V de 90°, contracción completa (Kindsvater-Shen, ISO 1438:2017)."""
    h = np.asarray(h, float)
    _limites((h < 0.06) | (h > 0.38), "Vertedero de 90°: la carga válida va de 6 a 38 cm.")
    return (0.578 * 8 / 15 * np.sqrt(2 * G) * (h + 0.00085) ** 2.5)[()]


def rectangular(b, p, h):
    """Ficha 5.2. Rectangular sin contracción (ISO 1438:2017). Omite el ajuste milimétrico del ancho."""
    h = np.asarray(h, float)
    _limites(h < 0.03, "Rectangular ISO: la carga mínima es 3 cm.")
    return ((0.602 + 0.083 * h / p) * 2 / 3 * np.sqrt(2 * G) * b * (h + 0.001) ** 1.5)[()]


def francis(longitud, h):
    """Ficha 5.2. Rectangular con dos contracciones."""
    h = np.asarray(h, float)
    _limites(h > longitud / 3 + 1e-9, "Francis: h no debe superar L/3.")
    return (3.33 * PIE**0.5 * (longitud - 0.2 * h) * h**1.5)[()]


def cipolletti(longitud, h):
    """Ficha 5.2. Trapezoidal con taludes 1:4."""
    h = np.asarray(h, float)
    _limites(h > longitud / 3 + 1e-9, "Cipolletti: h no debe superar L/3.")
    _limites(h < 0.06, "Cipolletti: la carga mínima es 6 cm.")
    return (3.367 * PIE**0.5 * longitud * h**1.5)[()]


def coeficientes_parshall(garganta: str) -> tuple[float, float]:
    """Ficha 5.3. K y n en unidades métricas."""
    c, n, _ = _PARSHALL[garganta]
    return c * PIE**3 / PIE**n, n


def parshall(garganta: str, ha, hb=None):
    """Ficha 5.3. Q = K·Ha^n en descarga libre. Con ``hb`` comprueba la sumergencia."""
    if garganta not in _PARSHALL:
        raise ValueError(f"Gargantas disponibles: {', '.join(_PARSHALL)}")
    if hb is not None:
        s = 100 * np.asarray(hb, float) / np.asarray(ha, float)
        _limites(s > _PARSHALL[garganta][2], f"Sumergencia mayor que {_PARSHALL[garganta][2]} %: el caudal real es menor; hay que corregir.")
    k, n = coeficientes_parshall(garganta)
    return k * np.asarray(ha, float)[()] ** n


def orificio(diametro, h, cd: float = 0.61):
    """Ficha 5.4. Orificio circular de arista viva; h, desde el centro hasta la superficie."""
    return cd * np.pi * diametro**2 / 4 * np.sqrt(2 * G * h)


def chorro(diametro, x, y):
    """Ficha 5.4. Tubo horizontal lleno; x e y, sobre el mismo borde del chorro. Exactitud: ±10 %."""
    return np.pi * diametro**2 / 4 * x * np.sqrt(G / (2 * y))

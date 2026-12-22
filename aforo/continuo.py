"""Unidad 6 · Sin contacto y continuo (fichas 6.1 a 6.3)."""
from __future__ import annotations

import warnings
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd

DATOS = Path(__file__).resolve().parent.parent / "datos"


def leer(nombre: str) -> pd.DataFrame:
    """Abre un archivo de la carpeta datos: "la_leche", "chosica", "sal" o "curva_gasto"."""
    return pd.read_csv(DATOS / f"{nombre}.csv")


def superficial(v_sup, d, b, alfa: float = 0.80, u_alfa: float = 0.15) -> dict:
    """Ficha 6.1. Q = α·Σ(v·d·b), con el intervalo que da la incertidumbre de α."""
    q = alfa * float((np.asarray(v_sup, float) * np.asarray(d, float) * b).sum())
    return {"Q": q, "Q_min": q * (1 - u_alfa), "Q_max": q * (1 + u_alfa)}


def manning(area, perimetro, pendiente, n):
    """Ficha 6.2. Q = (1/n)·A·R^(2/3)·S^(1/2). La pendiente es la de la superficie del agua."""
    return area * (area / perimetro) ** (2 / 3) * np.sqrt(pendiente) / n


@dataclass
class CurvaGasto:
    """Ficha 6.3. Q = a·(h − h0)^b."""
    a: float
    h0: float
    b: float
    r2: float = np.nan
    q_max: float = np.inf

    @classmethod
    def ajustar(cls, h, q) -> "CurvaGasto":
        """Busca el h0 que hace más recta la relación ln(Q) - ln(h − h0). Necesita al menos 5 aforos."""
        h, q = np.asarray(h, float), np.asarray(q, float)
        if len(h) < 5:
            raise ValueError("Con menos de 5 aforos no se ajustan tres parámetros con sentido.")
        mejor = None
        for h0 in np.linspace(h.min() - (h.max() - h.min()), h.min() - 0.002, 800):
            x, y = np.log(h - h0), np.log(q)
            b, la = np.polyfit(x, y, 1)
            r2 = np.corrcoef(x, y)[0, 1] ** 2
            if mejor is None or r2 > mejor.r2:
                mejor = cls(float(np.exp(la)), float(h0), float(b), float(r2), float(q.max()))
        return mejor

    def caudal(self, h):
        q = self.a * np.maximum(np.asarray(h, float) - self.h0, 0) ** self.b
        if np.any(q > 2 * self.q_max):
            warnings.warn("Extrapolas más de 2 veces el mayor caudal aforado: verifica con otro método.")
        return q[()]

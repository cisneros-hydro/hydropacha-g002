"""aforo: código de la guía HydroPacha G002, Métodos de aforo de fuentes de agua.

Caudales en m³/s y longitudes en metros, salvo que la función diga otra cosa.
"""
from . import calidad, continuo, dilucion, directos, estructuras, graficos, velocidad

__version__ = "1.0.0"
__all__ = ["directos", "velocidad", "dilucion", "estructuras", "continuo", "calidad", "graficos"]

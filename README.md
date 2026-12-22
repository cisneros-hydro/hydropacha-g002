# HydroPacha G002 · Métodos de aforo de fuentes de agua

Código de Python de la guía G002. Calcula el caudal con cada método, del balde al radar, y dice cuánto confiar en el resultado. Las funciones avisan cuando sales de los límites de un método.

## Empieza aquí

**Sin instalar nada:** abre un cuaderno en Google Colab.

| Unidad | Cuaderno | Qué harás |
|---|---|---|
| 1 | [Antes de medir](cuadernos/01_antes_de_medir.ipynb) | Convertir unidades y revisar la seguridad del vadeo |
| 2 | [Métodos directos](cuadernos/02_metodos_directos.ipynb) | Balde, flotadores y aforo diferencial |
| 3 | [Velocidad y área](cuadernos/03_velocidad_y_area.ipynb) | Del molinete al caudal, y cuántas verticales hacen falta |
| 4 | [Dilución con trazadores](cuadernos/04_dilucion.ipynb) | Calibrar k y calcular con sal |
| 5 | [Estructuras y tuberías](cuadernos/05_estructuras_y_tuberias.ipynb) | Vertederos, Parshall, orificios y chorros |
| 6 | [Sin contacto, continuo y calidad](cuadernos/06_sin_contacto_continuo_y_calidad.ipynb) | Manning, curva de gasto e incertidumbre |

Cada cuaderno tiene arriba un botón «Open in Colab» y termina con un reto.

**En tu computadora** (Python 3.10 o posterior):

```bash
git clone https://github.com/cisneros-hydro/hydropacha-g002.git
cd hydropacha-g002
pip install -r requirements.txt jupyter
jupyter notebook cuadernos
```

## Úsalo en tu código

```python
from aforo import velocidad, calidad

t = velocidad.seccion_central(x, d, v)              # incluye las orillas con d = 0 y v = 0
velocidad.revisar_franjas(t.pct)                    # franjas con más del 10 % del caudal
u = calidad.combinar(3, 5)                          # incertidumbres de área y velocidad, en %
calidad.informar(t.q.sum(), u)
```

## Qué hay en cada carpeta

- `aforo/`: las funciones, un módulo por tema. Cada una indica su ficha en la guía.
- `cuadernos/`: seis cuadernos ya ejecutados, uno por unidad.
- `datos/`: archivos de ejemplo y su [procedencia](datos/README.md).
- `pruebas/`: 21 pruebas que comprueban que el código reproduce las cifras impresas en la guía. Se ejecutan con `pip install pytest` y `pytest`.

## Límites

- **Seguridad:** la regla de vadeo es una ayuda, no un permiso. Con 0,93 m²/s o más no se entra, y la decisión final es de quien está en el sitio.
- Los coeficientes de vertederos y aforadores valen solo para las dimensiones y cargas normalizadas.
- El Parshall se calcula en descarga libre; si hay sumergencia, la función avisa pero no corrige.
- Una curva de gasto no se extrapola más allá de 2 veces el mayor caudal aforado.
- El código resume criterios de normas ISO; no reemplaza su texto.

## Fuentes de los métodos

ISO 748:2021, 1438:2017 y 9826:1992; SENAMHI (2018), *Manual de hidrometría*; U.S. Bureau of Reclamation (2001); Turnipseed y Sauer (2010); Hauet et al. (2018); Moore (2004, 2005). Las referencias completas están en la guía.

## Las tres guías

[G001 · Introducción a la hidrología](https://github.com/cisneros-hydro/hydropacha-g001) · [G002 · Métodos de aforo](https://github.com/cisneros-hydro/hydropacha-g002) · [G003 · Datos pluviométricos](https://github.com/cisneros-hydro/hydropacha-g003)

## Cómo citar

Cisneros Aguirre, Y. (2027). *Métodos de aforo de fuentes de agua: código de la guía G002* (versión 1.0.0) [Software]. HydroPacha.

## Licencia

El código y los cuadernos tienen [licencia MIT](LICENSE): puedes usarlos y modificarlos si conservas el aviso de autoría. La licencia no cubre los datos de `datos/`, que pertenecen a sus fuentes, ni la guía en PDF, que tiene todos los derechos reservados.

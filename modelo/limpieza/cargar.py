import zipfile
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parent.parent
NOMBRE = "vias_incidentes_2015_2019.csv"


def cargar(nombre=NOMBRE):
    for ruta in (RAIZ / nombre, RAIZ / "datos" / "vias" / nombre, RAIZ.parent / "datos" / "vias" / nombre):
        if ruta.exists():
            return pd.read_csv(ruta)
    comprimido = next(RAIZ.glob("vias*.zip"))
    with zipfile.ZipFile(comprimido) as z:
        with z.open(f"vias/{nombre}") as archivo:
            return pd.read_csv(archivo)

import pandas as pd

import p1_fechas
import p2_incidentes
import p3_lugar
import p4_zonas
from cargar import RAIZ, cargar

original = cargar()
df = original.copy()
for parte in (p1_fechas, p2_incidentes, p3_lugar, p4_zonas):
    df = parte.limpiar(df)
assert len(df) == len(original)

original_2019 = cargar("vias_incidentes_2019.csv")
assert original[original["anio"] == 2019].reset_index(drop=True).equals(original_2019)
df_2019 = df[df["anio"] == 2019]

resumen = cargar("vias_resumen_mensual_2015_2019.csv")
resumen["fecha"] = pd.to_datetime(resumen["fecha"])
llaves = ["anio", "mes", "clase_incidente", "gravedad"]
esperado = df.groupby(llaves).size().sort_index()
actual = resumen.set_index(llaves)["incidentes"].sort_index()
assert esperado.to_dict() == actual.to_dict()

for tabla, nombre in ((df, "vias_limpio.csv"), (df_2019, "vias_2019_limpio.csv"), (resumen, "vias_resumen_limpio.csv")):
    tabla.to_csv(RAIZ / nombre, index=False)
    print("Guardado", nombre, tabla.shape)

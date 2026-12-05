import pandas as pd

from cargar import cargar

DIAS = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]


def limpiar(df):
    df = df.copy()
    df["fecha"] = pd.to_datetime(df["fecha"], errors="coerce")
    df["franja"] = pd.cut(df["hora"], [-1, 5, 11, 17, 23], labels=["Madrugada 0-5", "Mañana 6-11", "Tarde 12-17", "Noche 18-23"])
    df["es_fin_de_semana"] = df["dia_semana"].isin(["sábado", "domingo"]).map({True: "SI", False: "NO"})
    return df


if __name__ == "__main__":
    df = limpiar(cargar())
    print("Fechas inválidas:", df["fecha"].isna().sum())
    print("Rango:", df["fecha"].min(), "a", df["fecha"].max())
    print("Año distinto a la fecha:", (df["fecha"].dt.year != df["anio"]).sum())
    print("Mes distinto a la fecha:", (df["fecha"].dt.month != df["mes"]).sum())
    print("Día distinto a la fecha:", (df["fecha"].dt.dayofweek.map(dict(enumerate(DIAS))) != df["dia_semana"]).sum())
    print("Horas fuera de 0-23:", (~df["hora"].between(0, 23)).sum())
    print(df["franja"].value_counts())

import pandas as pd

from cargar import cargar

NOMBRES = {
    "Ciclo Ruta": "Ciclorruta",
    "Interseccion": "Intersección",
    "Tramo de via": "Tramo de vía",
    "Tunel": "Túnel",
    "Via peatonal": "Vía peatonal",
}


def limpiar(df):
    df = df.copy()
    df["lugar"] = df["lugar"].str.strip().replace(NOMBRES).fillna("Sin información")
    return df


if __name__ == "__main__":
    original = cargar()
    df = limpiar(original)
    print("Vacíos originales:", original["lugar"].isna().sum())
    print(df["lugar"].value_counts())
    print(pd.crosstab([df["anio"], df["lugar"] == "Sin información"], df["hubo_muertos"]))

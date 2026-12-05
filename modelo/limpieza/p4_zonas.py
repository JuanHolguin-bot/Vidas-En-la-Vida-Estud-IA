import unicodedata

import pandas as pd

from cargar import cargar


def sin_tildes(texto):
    return "".join(c for c in unicodedata.normalize("NFD", texto.lower()) if not unicodedata.combining(c))


def preferido(nombres):
    conteo = nombres.value_counts()
    return max(conteo.index, key=lambda n: (sum(not c.isascii() for c in n), conteo[n]))


def limpiar(df):
    df = df.copy()
    df["comuna"] = df["comuna"].str.strip().fillna("Sin información")
    barrio = (
        df["barrio"]
        .str.strip()
        .str.replace(r"\s+", " ", regex=True)
        .str.replace(r"No\.\s*", "No. ", regex=True)
    )
    clave = barrio.map(sin_tildes, na_action="ignore")
    oficial = barrio.groupby(clave).agg(preferido)
    barrio = clave.map(oficial)
    barrio = barrio.mask(barrio.str.fullmatch(r"\d+|AUC\d+", na=False))
    df["barrio"] = barrio.fillna("Sin información")
    return df


if __name__ == "__main__":
    original = cargar()
    df = limpiar(original)
    print("Barrios vacíos originales:", original["barrio"].isna().sum())
    print("Barrios distintos antes:", original["barrio"].nunique())
    print("Barrios distintos después:", df["barrio"].nunique())
    print("Barrios sin información:", (df["barrio"] == "Sin información").sum())
    print("Comunas sin información:", (df["comuna"] == "Sin información").sum())

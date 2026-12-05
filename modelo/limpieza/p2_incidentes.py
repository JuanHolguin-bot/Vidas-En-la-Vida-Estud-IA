from cargar import cargar


def limpiar(df):
    df = df.copy()
    df["fila_repetida"] = df.duplicated(subset=[c for c in df.columns if c != "franja" and c != "es_fin_de_semana"]).map({True: "SI", False: "NO"})
    for columna in ["clase_incidente", "gravedad", "hubo_muertos"]:
        df[columna] = df[columna].str.strip()
    df["muerto"] = (df["hubo_muertos"] == "SI").astype(int)
    return df


if __name__ == "__main__":
    df = limpiar(cargar())
    print(df["clase_incidente"].value_counts())
    print(df["gravedad"].value_counts())
    print("Gravedad y hubo_muertos que no coinciden:", ((df["gravedad"] == "Con muertos") != (df["muerto"] == 1)).sum())
    print("Con muertos:", df["muerto"].sum())
    print("Con muertos en 2019:", df.loc[df["anio"] == 2019, "muerto"].sum())
    print("Filas repetidas marcadas (se conservan, no hay ID):", (df["fila_repetida"] == "SI").sum())

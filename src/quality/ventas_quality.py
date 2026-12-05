"""
Reglas de calidad para los datos de ventas
"""

import pandas as pd


def validar_cantidad(df_ventas: pd.DataFrame) -> pd.Series:
    """
    Identificar cantidades nulas o menores o iguales a 0
    """
    return (df_ventas["cantidad"].isna()) | (df_ventas["cantidad"] <= 0)


def validar_precio(df_ventas: pd.DataFrame) -> pd.Series:
    """
    Identificar precios unitarios nulos o menores o iguales a 0
    """
    return (df_ventas["precio_unitario"].isna()) | (df_ventas["precio_unitario"] <= 0)


def validar_descuento(df_ventas: pd.DataFrame) -> pd.Series:
    """
    Identifica descuentos nulos o fuera del rango 0-100
    """
    return (
        (df_ventas["descuento_pct"].isna())
        | (df_ventas["descuento_pct"] < 0)
        | (df_ventas["descuento_pct"] > 100)
    )


def validar_fecha(df_ventas: pd.DataFrame) -> pd.Series:
    """
    Identificar fechas nulas o que no pudieron convertirse
    """
    return df_ventas["fecha"].isna()


def validar_duplicados(df_ventas: pd.DataFrame) -> pd.Series:
    """
    Marca todas las filas con clave (venta_id, linea_id) repetidas
    """
    return df_ventas.duplicated(subset=["venta_id", "linea_id"], keep=False)


def diagnosticar_calidad(df_ventas: pd.DataFrame) -> pd.Series:
    """
    Marcar registros que incumplen al menos una regla de ventas
    """
    return (
        validar_cantidad(df_ventas)
        | validar_precio(df_ventas)
        | validar_descuento(df_ventas)
        | validar_fecha(df_ventas)
        | validar_duplicados(df_ventas)
    )


def obtener_motivos(registro: pd.Series) -> list[str]:
    """
    Convierte los indicadores booleanos de calidad de un registro en una lista
    """
    motivos = []

    if registro["error_cantidad"]:
        motivos.append("Cantidad invalida")
    if registro["error_precio"]:
        motivos.append("Precio invalido")
    if registro["error_descuento"]:
        motivos.append("Descuento invalido")
    if registro["error_fecha"]:
        motivos.append("Fecha invalida")
    if registro["error_duplicado"]:
        motivos.append("Clave duplicada")

    return motivos


def diagnosticar_calidad_detallada(df_ventas: pd.DataFrame) -> pd.DataFrame:
    """
    Construye un diagnostico detallado de calidad para cada registro
    """
    df_diagnostico = df_ventas[["venta_id", "linea_id", "source_row_number"]].copy()

    df_diagnostico["error_cantidad"] = validar_cantidad(df_ventas)
    df_diagnostico["error_precio"] = validar_precio(df_ventas)
    df_diagnostico["error_descuento"] = validar_descuento(df_ventas)
    df_diagnostico["error_fecha"] = validar_fecha(df_ventas)
    df_diagnostico["error_duplicado"] = validar_duplicados(df_ventas)

    df_diagnostico["motivos_calidad"] = df_diagnostico.apply(obtener_motivos, axis=1)
    df_diagnostico["tiene_problemas"] = df_diagnostico["motivos_calidad"].apply(bool)

    return df_diagnostico


def construir_vista_investigacion(
    records: list[dict],
    df_diagnostico: pd.DataFrame,
) -> pd.DataFrame:
    """
    Recupera los registros originales de las filas que presentaron problemas
    """
    df_original = pd.DataFrame(records)
    if "source_row_number" not in df_original.columns:
        df_original["source_row_number"] = range(2, len(df_original) + 2)

    diagnostico_problemas = df_diagnostico.loc[
        df_diagnostico["tiene_problemas"],
        ["source_row_number", "motivos_calidad", "tiene_problemas", "estado_calidad"],
    ].copy()

    df_investigacion = diagnostico_problemas.merge(
        df_original,
        on="source_row_number",
        how="left",
        validate="one_to_one",
    )

    return df_investigacion
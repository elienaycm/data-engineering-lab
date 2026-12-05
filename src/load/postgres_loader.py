import os
from pathlib import Path

import psycopg
from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
load_dotenv(PROJECT_ROOT / ".env")


def conectar_posgres():
    """Establece una conexión en PostgreSQL"""

    dbname = os.getenv("POSTGRES_DATABASE")
    user = os.getenv("POSTGRES_USER")
    password = os.getenv("POSTGRES_PASSWORD")

    if not all([dbname, user, password]):
        raise ValueError("Faltan variables de configuración para PostgreSQL")

    conexion = psycopg.connect(
        host=os.getenv("POSTGRES_HOST", "localhost"),
        port=int(os.getenv("POSTGRES_PORT", "5432")),
        dbname=dbname,
        user=user,
        password=password,
    )

    return conexion


def limpiar_ventas(conexion):
    """Vacia las tablas antes de una carga FULL"""
    with conexion.cursor() as cursor:
        cursor.execute("TRUNCATE TABLE raw.ventas, raw.ventas_problemas")


def cargar_ventas_aptas(df_aptos, conexion, archivo_origen, hash_archivo):
    """Guarda las ventas aptas en modo FULL (ignora duplicados)"""

    sql = """
        INSERT INTO raw.ventas (
            source_row_number,
            estado_calidad,
            venta_id,
            linea_id,
            fecha,
            cliente_id,
            producto_id,
            sucursal_id,
            cantidad,
            precio_unitario,
            descuento_pct,
            archivo_origen,
            hash_archivo
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        ON CONFLICT (venta_id, linea_id)
        DO NOTHING
    """

    registros_insertados = 0
    with conexion.cursor() as cursor:
        for fila in df_aptos.itertuples(index=False):
            valores = (
                int(fila.source_row_number),
                fila.estado_calidad,
                fila.venta_id,
                fila.linea_id,
                fila.fecha.date(),
                fila.cliente_id,
                fila.producto_id,
                fila.sucursal_id,
                int(fila.cantidad),
                float(fila.precio_unitario),
                int(fila.descuento_pct),
                archivo_origen,
                hash_archivo,
            )

            cursor.execute(sql, valores)
            registros_insertados += cursor.rowcount

    return registros_insertados


def cargar_ventas_incremental(df_aptos, conexion, archivo_origen, hash_archivo):
    """Guarda o actualiza ventas aptas en modo INCREMENTAL (UPSERT)"""

    sql_upsert = """
        INSERT INTO raw.ventas (
            source_row_number,
            estado_calidad,
            venta_id,
            linea_id,
            fecha,
            cliente_id,
            producto_id,
            sucursal_id,
            cantidad,
            precio_unitario,
            descuento_pct,
            archivo_origen,
            hash_archivo
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        ON CONFLICT (venta_id, linea_id)
        DO UPDATE SET
            source_row_number = EXCLUDED.source_row_number,
            estado_calidad = EXCLUDED.estado_calidad,
            fecha = EXCLUDED.fecha,
            cliente_id = EXCLUDED.cliente_id,
            producto_id = EXCLUDED.producto_id,
            sucursal_id = EXCLUDED.sucursal_id,
            cantidad = EXCLUDED.cantidad,
            precio_unitario = EXCLUDED.precio_unitario,
            descuento_pct = EXCLUDED.descuento_pct,
            archivo_origen = EXCLUDED.archivo_origen,
            hash_archivo = EXCLUDED.hash_archivo
    """

    registros_procesados = 0
    with conexion.cursor() as cursor:
        for fila in df_aptos.itertuples(index=False):
            valores = (
                int(fila.source_row_number),
                fila.estado_calidad,
                fila.venta_id,
                fila.linea_id,
                fila.fecha.date(),
                fila.cliente_id,
                fila.producto_id,
                fila.sucursal_id,
                int(fila.cantidad),
                float(fila.precio_unitario),
                int(fila.descuento_pct),
                archivo_origen,
                hash_archivo,
            )

            cursor.execute(sql_upsert, valores)
            registros_procesados += cursor.rowcount

    return registros_procesados


def cargar_ventas_problemas(df_problemas, conexion, archivo_origen=None, hash_archivo=None):
    """Guarda evidencia original de rechazados o revision"""

    sql = """
        INSERT INTO raw.ventas_problemas (
            source_row_number,
            motivos_calidad,
            tiene_problemas,
            estado_calidad,
            venta_id,
            linea_id,
            fecha,
            cliente_id,
            producto_id,
            sucursal_id,
            cantidad,
            precio_unitario,
            descuento_pct,
            archivo_origen,
            hash_archivo
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        ON CONFLICT (hash_archivo, source_row_number)
        DO NOTHING
    """

    registros_insertados = 0
    with conexion.cursor() as cursor:
        for fila in df_problemas.itertuples(index=False):
            valores = (
                int(fila.source_row_number),
                fila.motivos_calidad,
                bool(fila.tiene_problemas),
                fila.estado_calidad,
                fila.venta_id,
                fila.linea_id,
                fila.fecha,
                fila.cliente_id,
                fila.producto_id,
                fila.sucursal_id,
                fila.cantidad,
                fila.precio_unitario,
                fila.descuento_pct,
                archivo_origen or getattr(fila, "archivo_origen", "ventas.csv"),
                hash_archivo or getattr(fila, "hash_archivo", None),
            )

            cursor.execute(sql, valores)
            registros_insertados += cursor.rowcount

    return registros_insertados
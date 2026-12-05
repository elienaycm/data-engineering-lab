"""
Contrato de datos para el proyecto Estancia Valle
"""

# Columnas obligatorias para operaciones_sql_export.csv
OPERACIONES_COLUMNS: list[str] = [
    "id_operacion",
    "fecha",
    "id_cliente",
    "id_producto",
    "cantidad",
    "precio_unitario",
    "descuento_pct",
    "ingreso_neto",
    "costo_directo",
    "canal",
    "dispositivo",
    "id_campana",
]

# Columnas obligatorias para clientes_sql_export.csv
CLIENTES_COLUMNS: list[str] = [
    "id_cliente",
    "grupo_edad",
    "genero",
    "zona",
]

# Columnas obligatorias para productos_sql_export.csv
PRODUCTOS_COLUMNS: list[str] = [
    "id_producto",
    "nombre",
    "categoria",
    "precio_base",
]

# Columnas obligatorias para campanas.csv
CAMPANAS_COLUMNS: list[str] = [
    "id_campana",
    "periodo",
    "canal",
    "inversion",
]

# Columnas obligatorias para trafico_web.csv
TRAFICO_COLUMNS: list[str] = [
    "periodo",
    "id_campana",
    "canal",
    "dispositivo",
    "grupo_edad",
    "genero",
    "sesiones",
    "sesiones_con_compra",
    "sesiones_rebote",
    "duracion_total_seg",
]

# transformar datos===========================================
# tipos de datos de string los que sean necesarios a int y al tipo 
# de formato por ejemplo si es bolleanos, si tienes a decimal 
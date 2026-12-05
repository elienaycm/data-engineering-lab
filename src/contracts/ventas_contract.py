"""
Contrato estructural de la fuente ventas.csv

Politica del contrato:
El contrato sera estricto:
- Falta una columna -> ERROR
- Cuando aparece una columna desconocida -> ERROR
- Hay encabezado duplicado -> ERROR

Los siguientes casos pueden pasar:
- Fecha invalida
- Precio -> ABC
- Cantidad negativa
- NULL

porque son problemas de contenido, no de estructura
"""

REQUIRED_COLUMNS = [
    "venta_id",
    "linea_id",
    "fecha",
    "cliente_id",
    "producto_id",
    "sucursal_id",
    "cantidad",
    "precio_unitario",
    "descuento_pct",
]

# El contrato define que esperamos, mientras que el extractor define como leemos el csv
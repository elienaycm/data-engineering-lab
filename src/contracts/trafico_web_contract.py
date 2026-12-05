"""
Contrato estructural de la fuente trafico_web.csv

Politica del contrato:
El contrto sera estricto:
- Falta una columna -> ERROR
- Cuando aparece una columna desconocida -> PERMITIDO
- Hay encabezado duplicado -> ERROR

Los siguentes casos pueden pasar:
- Fecha invalida
- Precio -> ABC
- Cantidad negativa
- NULL

por que son problemas de contenido, no de estructura 
"""

REQUIERE_COLUMNS = [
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


# El contrato define que esperamos, mientras que el extractor define como leemos el csv

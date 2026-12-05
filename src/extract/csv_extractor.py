"""
Extractor genérico de archivos CSV

Responsabilidades:
1. Verificar que el archivo exista y que sea un CSV
2. Abrirlo
3. Leer encabezados
4. Validar el contrato
5. Leer Registros
6. Regresar list[dict]
"""

import csv
import logging
from pathlib import Path

logger = logging.getLogger(__name__)


# ==================== FUNCIÓN QUE VALIDA LA EXISTENCIA DE UN ARCHIVO ====================
def validate_file(file_path: Path) -> None:
    """Valida que la ruta exista y que sea un archivo CSV."""
    if not file_path.exists():
        raise FileNotFoundError(f"No existe el archivo: {file_path}")

    if not file_path.is_file():
        raise ValueError(f"La ruta no corresponde a un archivo: {file_path}")


# ==================== FUNCIÓN QUE VALIDA LAS COLUMNAS ====================
def validate_columns(
    actual_columns: list[str], required_columns: list[str]
) -> None:
    """Valida estrictamente la estructura del archivo."""
    actual_set = set(actual_columns)
    required_set = set(required_columns)

    missing_columns = required_set - actual_set

    seen_columns: set[str] = set()
    duplicated_columns: set[str] = set()

    for colum in actual_columns:
        if colum in seen_columns:
            duplicated_columns.add(colum)
        else:
            seen_columns.add(colum)

    if missing_columns or duplicated_columns:
        message = "El archivo no cumple con el contrato estructural."

        if missing_columns:
            message += f"\nColumnas faltantes: {sorted(missing_columns)}"

        if duplicated_columns:
            message += f"\nColumnas duplicadas: {sorted(duplicated_columns)}"

        raise ValueError(message)


# ==================== FUNCIÓN PRINCIPAL DE EXTRACCIÓN ====================
def extract_csv(
    file_path: Path, required_columns: list[str]
) -> list[dict[str, str]]:
    """Extrae registros después de validar la estructura del CSV."""
    logger.info("Iniciando extracción de archivo CSV: %s", file_path.name)

    validate_file(file_path)

    with open(file_path, mode="r", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        if reader.fieldnames is None:
            raise ValueError("El archivo CSV no tiene encabezados")

        actual_columns: list[str] = []

        for colum in reader.fieldnames:
            actual_columns.append(colum.strip())

        validate_columns(actual_columns, required_columns)

        reader.fieldnames = actual_columns

        logger.info("Contrato estructural validado correctamente")

        records = []

        for row_number, record in enumerate(reader, start=2):
            if None in record:
                raise ValueError(
                    f"Fila {row_number}: contiene mas campos que el encabezado"
                )

            if any(value is None for value in record.values()):
                raise ValueError(
                    f"Fila {row_number}: contiene menos campos que el encabezado"
                )

            record["source_row_number"] = row_number
            records.append(record)

        logger.info("Registros extraídos: %s", len(records))

        return records
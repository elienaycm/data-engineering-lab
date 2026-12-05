"""
Módulo para la extracción y validación de archivos CSV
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
def validate_columns(file_path: Path, required_columns: set) -> None:
    """Valida que el archivo CSV contenga las columnas requeridas."""
    with open(file_path, mode="r", encoding="utf-8-sig") as file:
        reader = csv.reader(file)
        headers = set(next(reader))

    missing_columns = required_columns - headers

    if missing_columns:
        raise ValueError(
            f"El archivo {file_path.name} no contiene las columnas requeridas: {missing_columns}"
        )


# ==================== FUNCIÓN PRINCIPAL DE EXTRACCIÓN ====================
def extract_csv(file_path: Path, required_columns: set) -> list[dict]:
    """Extrae la información de un archivo CSV tras validar su existencia y estructura."""
    validate_file(file_path)
    validate_columns(file_path, required_columns)

    records = []
    # CORRECCIÓN: Se utiliza "utf-8-sig" también aquí para remover el BOM (\ufeff) de las llaves del diccionario
    with open(file_path, mode="r", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        for row in reader:
            records.append(row)

    return records
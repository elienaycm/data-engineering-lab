-- ==========================================================
-- DATA ENGINEERING LAB
-- Tabla de evidencia de ventas rechazadas o en revision
-- ==========================================================

CREATE TABLE IF NOT EXISTS raw.ventas_problemas (
    source_row_number BIGINT NOT NULL,
    motivos_calidad TEXT[] NOT NULL,
    tiene_problemas BOOLEAN NOT NULL,
    estado_calidad TEXT NOT NULL,
    venta_id TEXT,
    linea_id TEXT,
    fecha TEXT,
    cliente_id TEXT,
    producto_id TEXT,
    sucursal_id TEXT,
    cantidad TEXT,
    precio_unitario TEXT,
    descuento_pct TEXT,
    archivo_origen TEXT,
    hash_archivo TEXT NOT NULL,
    CONSTRAINT uq_raw_ventas_problemas
    UNIQUE (hash_archivo, source_row_number)
);
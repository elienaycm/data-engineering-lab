WITH origen AS (

    select *
    FROM {{source('raw', 'ventas')}}

),

estandarizado as (
    SELECT 
        venta_id,
        linea_id,
        fecha,
        NULLIF(cliente_id, '') AS cliente_id,
        producto_id,
        sucursal_id,
        cantidad,
        precio_unitario,
        descuento_pct
    From origen
)

select * from estandarizado
-- Consulta 1: Auditoria cruzada entre entregas en campo y registros del ERP
SELECT 
    e.orden_id,
    COALESCE(d.cliente, 'NO REGISTRADO EN ERP') AS cliente,
    e.transportista,
    e.horas_transito,
    COALESCE(d.monto_usd, 0) AS monto_usd,
    CASE 
        WHEN d.orden_id IS NULL THEN 'FUGA: Entregado sin registro en ERP'
        WHEN d.estado_erp = 'PENDIENTE' THEN 'ALERTA: Entregado sin facturar'
        WHEN e.horas_transito > 24 THEN 'SLA: Entrega fuera de tiempo (>24h)'
        WHEN e.evidencia_foto = 'NO' THEN 'AUDITORIA: Falta foto de respaldo'
        ELSE 'OK'
    END AS tipo_anomalia
    
FROM entregas e
LEFT JOIN despachos d ON e.orden_id = d.orden_id
WHERE d.orden_id IS NULL 
   OR d.estado_erp = 'PENDIENTE' 
   OR e.horas_transito > 24 
   OR e.evidencia_foto = 'NO'
ORDER BY monto_usd DESC;

-- Consulta 2: Resumen operativo y cumplimiento de SLA por transportista
SELECT 
    transportista,
    COUNT(*) AS total_entregas,
    ROUND(AVG(horas_transito), 1) AS promedio_horas,
    SUM(CASE WHEN horas_transito > 24 THEN 1 ELSE 0 END) AS entregas_fuera_sla
FROM entregas
GROUP BY transportista
ORDER BY entregas_fuera_sla DESC;
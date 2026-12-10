import os
import csv
import sqlite3

os.makedirs("output", exist_ok=True)

conn = sqlite3.connect(":memory:")
cur = conn.cursor()

cur.execute("""
    CREATE TABLE despachos (
        orden_id TEXT PRIMARY KEY,
        cliente TEXT,
        monto_usd REAL,
        estado_erp TEXT
    )
""")

cur.execute("""
    CREATE TABLE entregas (
        orden_id TEXT PRIMARY KEY,
        transportista TEXT,
        horas_transito INTEGER,
        evidencia_foto TEXT
    )
""")

vistos_erp = set()
duplicados_erp = 0

with open("data/erp_dispatches.csv", "r", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        clean_id = row["orden_id"].strip().upper()
        if clean_id in vistos_erp:
            duplicados_erp += 1
            continue
        vistos_erp.add(clean_id)

        cur.execute(
            "INSERT INTO despachos VALUES (?, ?, ?, ?)",
            (
                clean_id,
                row["cliente"].strip(),
                float(row["monto_usd"]),
                row["estado_erp"].strip().upper(),
            ),
        )

vistos_log = set()
duplicados_log = 0

with open("data/logistics_deliveries.csv", "r", encoding="utf-8") as g:
    for row in csv.DictReader(g):
        clean_id = row["orden_id"].strip().upper()
        if clean_id in vistos_log:
            duplicados_log += 1
            continue
        vistos_log.add(clean_id)

        cur.execute(
            "INSERT INTO entregas VALUES (?, ?, ?, ?)",
            (
                clean_id,
                row["transportista"].strip(),
                int(row["horas_transito"]),
                row["evidencia_foto"].strip().upper(),
            ),
        )

with open("queries.sql", "r", encoding="utf-8") as q_file:
    consultas = [q.strip() for q in q_file.read().split(";") if q.strip()]

cur.execute(consultas[0])
headers = [desc[0] for desc in cur.description]
anomalias = cur.fetchall()

with open("output/anomalies_report.csv", "w", newline="", encoding="utf-8") as out:
    writer = csv.writer(out)
    writer.writerow(headers)
    writer.writerows(anomalias)

cur.execute(consultas[1])
resumen_choferes = cur.fetchall()

print("Análisis de registros:")
print(f"Registros ERP unicos: {len(vistos_erp)} (Duplicados eliminados: {duplicados_erp})")
print(f"Registros Logistica unicos: {len(vistos_log)} (Duplicados eliminados: {duplicados_log})")
print(f"Total anomalias detectadas: {len(anomalias)} -> Exportado a output/reporte_anomalias.csv\n")

print("Resumen de rendimiento por transportista")
for chofer, total, prom_h, fuera_sla in resumen_choferes:
    print(f"- {chofer}: {total} entregas | Promedio: {prom_h}h | Fuera de SLA (>24h): {fuera_sla}")

conn.close()
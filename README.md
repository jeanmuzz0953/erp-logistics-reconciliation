# erp-logistics-reconciliation
Automated ETL and data reconciliation pipeline in Python and SQL (SQLite) to audit ERP dispatches against field logistics deliveries.


This project focuses on building an automated ETL and data reconciliation pipeline to cross-reference ERP dispatch records against field logistics deliveries using Python and SQL.
The objective is to clean raw operational exports, detect billing leaks and delivery delays, and evaluate carrier performance based on transactional and transit-time variables.

## Project Workflow
1. Synthetic Data Generation (`generate_data.py`)
- Generation of simulated ERP dispatch records (`erp_dispatches.csv`) and field delivery logs (`logistics_deliveries.csv`)
- Injection of real-world operational errors: inconsistent ID casing, duplicate rows, unbilled orders, and ghost deliveries
2. Data Preprocessing & Normalization (`reconcile.py`)
- String standardization (`strip()` and `upper()`) applied to order IDs and categorical labels
- Deduplication of records using Python `set()` structures prior to database ingestion
- Data type casting for numeric metrics (`monto_usd` as float, `horas_transito` as integer)
3. Relational Modeling (`SQLite`)
- Creation of an in-memory relational database (`sqlite3`) with `despachos` and `entregas` tables
- Enforcement of `PRIMARY KEY` constraints on `orden_id`
4. Audit Queries & Anomaly Classification (`queries.sql`)
- Cross-table reconciliation using `LEFT JOIN` to match field deliveries against ERP records
- Rule-based classification via `CASE WHEN`:
  - `FUGA`: Delivered in field with no ERP record (`d.orden_id IS NULL`)
  - `ALERTA`: Delivered with pending invoice (`d.estado_erp = 'PENDIENTE'`)
  - `SLA`: Transit time exceeding 24 hours (`e.horas_transito > 24`)
  - `AUDITORIA`: Missing delivery photo proof (`e.evidencia_foto = 'NO'`)
5. Evaluation Metrics & Reporting
- Duplicate records filtered per source file
- Total flagged anomalies exported to `output/reporte_anomalias.csv`
- Carrier performance metrics (`GROUP BY transportista`): total deliveries, average transit hours, and SLA breaches

## Results
- ERP Dispatches (`erp_despachos.csv`):
  - Unique Records Loaded: 305
  - Duplicates Removed: 181
- Field Logistics (`logistica_entregas.csv`):
  - Unique Records Loaded: 315
  - Duplicates Removed: 222
- Audit & SLA Summary:
  - Total Anomalies Flagged: 150

## Key Insights
- String normalization and deduplication are essential before executing relational joins on raw operational CSV exports.
- Combining `LEFT JOIN` with `CASE WHEN` logic isolates potential revenue leaks (delivered but unbilled orders) in a single query.
- Aggregating delivery logs by carrier exposes SLA bottlenecks and transit-time outliers across drivers.
- Using an in-memory SQLite engine keeps complex audit queries modular in standalone `.sql` files with zero external dependencies.

## Conclusion
This project demonstrates how automated preprocessing, relational modeling, and structured SQL auditing replace error-prone manual spreadsheet cross-checks. Combining Python for data ingestion with SQLite for analytical querying provides a fast, reproducible workflow for supply chain reconciliation.

## Technologies Used
- Python 3
- SQL (SQLite3)
- CSV (Python Standard Library)

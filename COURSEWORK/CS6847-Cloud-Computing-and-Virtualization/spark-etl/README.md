# Spark Distributed Data Processing Demo

Run a PySpark ETL job locally (Standalone) and on Kubernetes (guide). Generates synthetic sales data (≥1M rows),
computes KPIs, and writes Parquet output.

## Local (Standalone)
```bash
pip install -r requirements.txt
python spark_job.py --rows 1000000 --out data/out
```

## Kubernetes (guide)
Use Spark's k8s mode with `spark-submit --master k8s://...`.
Reference manifests and command stubs are in `k8s/`.

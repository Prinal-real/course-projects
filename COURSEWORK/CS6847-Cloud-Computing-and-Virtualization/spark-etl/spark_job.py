import argparse, random, string, os
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, expr, sum as ssum, avg, countDistinct, percentile_approx

def synthesize(spark, n):
    import numpy as np
    import pandas as pd
    rng = np.random.default_rng(42)
    df = pd.DataFrame({
        "order_id": np.arange(n, dtype="int64"),
        "sku": rng.integers(1000, 9999, size=n),
        "qty": rng.integers(1, 5, size=n),
        "price": rng.uniform(10, 999, size=n).round(2),
        "region": rng.choice(["APAC","EMEA","AMER"], size=n, p=[0.35,0.30,0.35]),
        "channel": rng.choice(["store","web","mobile"], size=n, p=[0.4,0.4,0.2])
    })
    return spark.createDataFrame(df)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rows", type=int, default=1_000_000)
    ap.add_argument("--out", default="data/out")
    args = ap.parse_args()

    spark = SparkSession.builder.appName("SparkETL-Demo").getOrCreate()
    df = synthesize(spark, args.rows)

    df = df.withColumn("amount", col("qty")*col("price"))
    kpi = df.groupBy("region","channel").agg(
        ssum("amount").alias("revenue"),
        avg("amount").alias("avg_order_value"),
        countDistinct("order_id").alias("orders"),
        percentile_approx("amount", 0.95).alias("p95_amount")
    )
    kpi.show(10, truncate=False)

    df.write.mode("overwrite").parquet(args.out + "/fact_orders")
    kpi.write.mode("overwrite").parquet(args.out + "/kpi")
    print("Wrote Parquet to", args.out)

if __name__ == "__main__":
    main()

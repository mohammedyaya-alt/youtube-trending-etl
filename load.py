import sqlite3
import os
from pyspark.sql import SparkSession
from config import DB_PATH

def run():
    spark = SparkSession.builder \
        .appName("youtube-trending-etl") \
        .getOrCreate()
    spark.sparkContext.setLogLevel("ERROR")

    df = spark.read.parquet("data/transformed/trending")

    # convert to pandas then load into sqlite
    pandas_df = df.toPandas()

    os.makedirs("data", exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    pandas_df.to_sql("fact_videos", conn, if_exists="replace", index=False)
    conn.close()

    print(f"loaded {len(pandas_df)} rows into {DB_PATH}")
    spark.stop()

if __name__ == "__main__":
    run()
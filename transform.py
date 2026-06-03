from pyspark.sql import SparkSession
from pyspark.sql.functions import col, when, hour, dayofweek, to_timestamp, explode
import json, os
from config import RAW_OUTPUT

def load_all_videos(raw_dir):
    all_videos = []
    for file in os.listdir(raw_dir):
        if file.endswith(".json"):
            with open(f"{raw_dir}/{file}") as f:
                data = json.load(f)
                all_videos.extend(data.get("items", []))
    return all_videos

def run():
    spark = SparkSession.builder \
        .appName("youtube-trending-etl") \
        .getOrCreate()
    spark.sparkContext.setLogLevel("ERROR")

    videos = load_all_videos(RAW_OUTPUT)
    df = spark.read.json(spark.sparkContext.parallelize([json.dumps(v) for v in videos]))

    df = df.select(
        col("id").alias("video_id"),
        col("snippet.title").alias("title"),
        col("snippet.channelTitle").alias("channel"),
        col("snippet.publishedAt").alias("published_at"),
        col("snippet.categoryId").alias("category_id"),
        col("statistics.viewCount").alias("view_count"),
        col("statistics.likeCount").alias("like_count"),
        col("statistics.commentCount").alias("comment_count"),
    )

    df = df.withColumn("view_count", col("view_count").cast("long"))
    df = df.withColumn("like_count", col("like_count").cast("long"))
    df = df.withColumn("comment_count", col("comment_count").cast("long"))
    df = df.withColumn("published_at", to_timestamp(col("published_at")))
    df = df.withColumn("hour_of_day", hour(col("published_at")))
    df = df.withColumn("day_of_week", dayofweek(col("published_at")))
    df = df.withColumn("engagement_rate",
        (col("like_count") / col("view_count") * 100).cast("double"))
    df = df.withColumn("view_tier",
        when(col("view_count") >= 10_000_000, "viral")
        .when(col("view_count") >= 1_000_000, "high")
        .when(col("view_count") >= 100_000, "medium")
        .otherwise("low"))

    os.makedirs("data/transformed", exist_ok=True)
    df.write.mode("overwrite").parquet("data/transformed/trending")
    print(f"transformed {df.count()} videos")
    spark.stop()

if __name__ == "__main__":
    run()
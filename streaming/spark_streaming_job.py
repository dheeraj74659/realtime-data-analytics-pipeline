from pyspark.sql import SparkSession
from pyspark.sql.functions import from_json, col, window
from pyspark.sql.types import StructType, StringType, DoubleType

spark = SparkSession.builder \
    .appName("IoT-Streaming-Pipeline") \
    .getOrCreate()

schema = StructType() \
    .add("device_id", StringType()) \
    .add("temperature", DoubleType()) \
    .add("humidity", DoubleType()) \
    .add("timestamp", StringType())

df = spark.readStream \
    .format("kinesis") \
    .option("streamName", "iot-stream") \
    .option("region", "us-east-1") \
    .option("startingposition", "latest") \
    .load()

parsed_df = df.selectExpr("CAST(data AS STRING)") \
    .select(from_json(col("data"), schema).alias("data")) \
    .select("data.*")

aggregated_df = parsed_df \
    .withWatermark("timestamp", "2 minutes") \
    .groupBy(
        window(col("timestamp"), "1 minute"),
        col("device_id")
    ) \
    .avg("temperature", "humidity")

query = aggregated_df.writeStream \
    .format("delta") \
    .outputMode("append") \
    .option("checkpointLocation", "/mnt/checkpoints/iot") \
    .start("/mnt/delta/iot_aggregated")

query.awaitTermination()

-- Create Bronze Table (Raw Streaming Data)
CREATE TABLE IF NOT EXISTS iot_bronze (
    device_id STRING,
    temperature DOUBLE,
    humidity DOUBLE,
    timestamp TIMESTAMP
)
USING DELTA
PARTITIONED BY (date(timestamp))
LOCATION '/mnt/delta/iot_bronze';

-- Create Silver Table (Cleaned & Enriched Data)
CREATE TABLE IF NOT EXISTS iot_silver (
    device_id STRING,
    avg_temperature DOUBLE,
    avg_humidity DOUBLE,
    window_start TIMESTAMP,
    window_end TIMESTAMP
)
USING DELTA
PARTITIONED BY (date(window_start))
LOCATION '/mnt/delta/iot_silver';

-- Optimize for Query Performance
OPTIMIZE iot_silver
ZORDER BY (device_id);

-- Cleanup old files
VACUUM iot_silver RETAIN 168 HOURS;

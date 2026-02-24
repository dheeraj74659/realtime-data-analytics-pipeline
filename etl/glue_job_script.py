import sys
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job

args = getResolvedOptions(sys.argv, ['IoT Data Processing Job'])

sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = Job(glueContext)
job.init(args['JOB_NAME'], args)

source_df = glueContext.create_dynamic_frame.from_catalog(
    database="iot_database",
    table_name="iot_aggregated_table"
)

transformed_df = ApplyMapping.apply(
    frame=source_df,
    mappings=[
        ("device_id", "string", "device_id", "string"),
        ("avg_temperature", "double", "avg_temperature", "double"),
        ("avg_humidity", "double", "avg_humidity", "double")
    ]
)

glueContext.write_dynamic_frame.from_options(
    frame=transformed_df,
    connection_type="s3",
    connection_options={"path": "s3://iot-analytics-refined/"},
    format="parquet"
)

job.commit()

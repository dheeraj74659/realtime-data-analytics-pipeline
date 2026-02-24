import json
import boto3
import random
import time
from datetime import datetime

STREAM_NAME = "iot-stream"

kinesis_client = boto3.client("kinesis", region_name="us-east-1")

def generate_iot_data():
    return {
        "device_id": f"device_{random.randint(1,100)}",
        "temperature": round(random.uniform(20, 100), 2),
        "humidity": round(random.uniform(30, 90), 2),
        "timestamp": datetime.utcnow().isoformat()
    }

def send_to_kinesis():
    while True:
        data = generate_iot_data()
        kinesis_client.put_record(
            StreamName=STREAM_NAME,
            Data=json.dumps(data),
            PartitionKey=data["device_id"]
        )
        print(f"Sent: {data}")
        time.sleep(1)

if __name__ == "__main__":
    send_to_kinesis()

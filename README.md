# 🚀 Real-Time IoT Analytics Pipeline

## 📌 Project Overview

Designed and implemented a production-grade real-time data analytics pipeline to ingest, process, and analyze streaming IoT device data.

The system enables near real-time reporting, anomaly detection, and operational monitoring with optimized latency and a scalable cloud-native architecture.

---

## 🏗️ Architecture Overview

### 🔄 Data Flow

IoT Devices → Amazon Kinesis Data Streams → Apache Spark Structured Streaming (Databricks) → Delta Lake → BI Reporting  

**Monitoring:** Amazon CloudWatch & Datadog  

---

## 🛠️ Tech Stack

- **Amazon Kinesis Data Streams** – Real-time data ingestion  
- **Apache Spark Structured Streaming** – Distributed stream processing  
- **Databricks** – Managed Spark environment  
- **Delta Lake** – ACID-compliant real-time storage  
- **AWS Glue** – ETL and data catalog management  
- **Amazon CloudWatch** – AWS-native monitoring  
- **Datadog** – Infrastructure & application monitoring  

---

## ✨ Key Features

- Low-latency stream processing  
- Fault-tolerant checkpointing  
- Schema enforcement using Delta Lake  
- End-to-end monitoring integration  
- Scalable cloud-native architecture  

---

## 📈 Monitoring & Reliability

- CloudWatch metrics for ingestion health  
- Spark job monitoring  
- Datadog dashboards for end-to-end observability  
- Alerting for late data & processing lag  

---

## 🏭 Production Considerations

- Exactly-once processing semantics  
- Auto-scaling clusters  
- Secure IAM role configuration  
- Cost-optimized storage lifecycle policies  
- Disaster recovery strategy  

---

## 🎯 Outcome

This project demonstrates strong capabilities in:

- Real-time distributed systems  
- Cloud-native data engineering  
- Performance tuning at scale  
- Production-grade reliability  
- Observability and monitoring best practices  

---

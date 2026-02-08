# Azure Databricks Ingestion Pipeline

### **Overview**
A production-grade ingestion engine designed to handle **5GB daily increments** and a **10TB historical dataset** using Azure Databricks and Delta Lake.

### **Architecture Highlights**
* **Auto Loader**: Used for high-volume file ingestion with schema evolution.
* **Fault Tolerance**: Implemented `to_timestamp` (TRY_CAST logic) to prevent pipeline crashes from malformed dates.
* **Performance**: Implemented **Year/Month partitioning** and **Z-Ordering** to optimize query performance on large-scale history.
* **Security**: Integrated with **Azure Key Vault** for secret management.
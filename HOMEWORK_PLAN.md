# Homework Plan: Yellow Taxi Trip Records Data Pipeline

## Task Overview
Load Yellow Taxi Trip Records (January-June 2024) Parquet files into Google Cloud Storage and create external tables in BigQuery.

## Information Gathered
- **Data Source**: NYC TLC Yellow Taxi Trip Records (Jan-Jun 2024)
- **Data Format**: Parquet files
- **Destination**: Google Cloud Storage (GCS) bucket
- **Final Target**: BigQuery external tables using PARQUET option
- **Total Files**: 6 Parquet files (one per month)

## Files Created

### ✅ 1. load_yellow_taxi_data.py - COMPLETED
**Purpose**: Python script to download and upload Yellow Taxi data to GCS

**Features**:
- Downloads Parquet files from NYC TLC website for Jan-Jun 2024
- Supports both direct streaming and local download + upload
- Validates Parquet files before upload
- Generates BigQuery SQL automatically
- Includes comprehensive logging and error handling

### ✅ 2. DLT_upload_to_GCP.ipynb - COMPLETED
**Purpose**: Jupyter notebook using DLT (Data Load Tool) to upload data to GCP

**Features**:
- Step-by-step Jupyter notebook
- DLT pipeline configuration
- Direct GCS upload alternative
- Built-in BigQuery table creation
- Verification and summary sections

### ✅ 3. README.md - COMPLETED
**Purpose**: Comprehensive documentation

**Contents**:
- Setup instructions
- Usage examples
- BigQuery SQL examples
- Troubleshooting guide

## Implementation Steps - Status

### ✅ Step 1: Create Python Script (load_yellow_taxi_data.py)
- [x] Import required libraries (google.cloud.storage, requests, os, etc.)
- [x] Define configuration variables (bucket name, source URLs)
- [x] Create function to download Parquet files from NYC TLC
- [x] Create function to upload files to GCS
- [x] Implement main execution flow
- [x] Add error handling and logging
- [x] Generate BigQuery SQL

### ✅ Step 2: Create DLT Jupyter Notebook (DLT_upload_to_GCP.ipynb)
- [x] Set up DLT configuration
- [x] Create pipeline to load data to GCS
- [x] Add data validation checks
- [x] Include BigQuery table creation
- [x] Document the process

### ✅ Step 3: Documentation and Verification
- [x] Update README.md with instructions
- [x] Verify all 6 files are in GCS bucket (instructions included)
- [x] Document BigQuery external table creation using PARQUET option

## Requirements
- Google Cloud Platform account
- GCS bucket with proper permissions
- Service Account with GCS Admin privileges OR authenticated Google SDK
- Python 3.8+ with required packages:
  - google-cloud-storage
  - pandas
  - requests
  - dlt (for notebook, optional)
  - google-cloud-bigquery (for notebook)

## How to Use

### Python Script
```bash
# Install dependencies
pip install google-cloud-storage pandas requests

# Run with authentication
export GOOGLE_APPLICATION_CREDENTIALS="/path/to/service-account.json"

# Execute
python load_yellow_taxi_data.py --bucket your-bucket-name
```

### Jupyter Notebook
1. Open `DLT_upload_to_GCP.ipynb`
2. Set your bucket name in configuration cell
3. Run all cells sequentially
4. Review BigQuery SQL output

## BigQuery Table Creation

### External Table (PARQUET format)
```sql
CREATE OR REPLACE EXTERNAL TABLE `project.dataset.external_yellow_tripdata`
OPTIONS (
    format = 'PARQUET',
    uris = [
        'gs://bucket/yellow_tripdata_2024-01.parquet',
        'gs://bucket/yellow_tripdata_2024-02.parquet',
        'gs://bucket/yellow_tripdata_2024-03.parquet',
        'gs://bucket/yellow_tripdata_2024-04.parquet',
        'gs://bucket/yellow_tripdata_2024-05.parquet',
        'gs://bucket/yellow_tripdata_2024-06.parquet'
    ]
);
```

### Materialized Table (NOT partitioned/clustered)
```sql
CREATE OR REPLACE TABLE `project.dataset.yellow_tripdata`
AS SELECT * FROM `project.dataset.external_yellow_tripdata`;
```

---
**Status**: ✅ COMPLETED

All files have been created and are ready for use!

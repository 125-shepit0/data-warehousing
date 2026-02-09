# Module 3 Homework: Data Warehousing & BigQuery

## Repository Overview
This repository contains solutions for the BigQuery Data Warehousing homework using Yellow Taxi Trip Records (January - June 2024).

## Files Included
| File | Description |
|------|-------------|
| `load_yellow_taxi_data.py` | Python script to download NYC TLC Parquet files and upload to GCS |
| `DLT_upload_to_GCP.ipynb` | Jupyter notebook with DLT for data loading to GCP |
| `count_records.py` | Script to count total records in Yellow Taxi Trip data |
| `README.md` | This comprehensive homework solution documentation |

## Data Setup

### Data Source
- **URL**: https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page
- **Format**: Parquet
- **Time Period**: January - June 2024 (6 files)
- **Files**: `yellow_tripdata_2024-01.parquet` through `yellow_tripdata_2024-06.parquet`

### Loading Data to GCS
Two methods are provided to load data into Google Cloud Storage:

#### Method 1: Python Script
```bash
# Install dependencies
pip install google-cloud-storage pandas requests

# Run with authentication
export GOOGLE_APPLICATION_CREDENTIALS="/path/to/service-account.json"

# Execute
python load_yellow_taxi_data.py --bucket your-bucket-name
```

#### Method 2: DLT Jupyter Notebook
Open `DLT_upload_to_GCP.ipynb` in Jupyter Lab or Colab and run all cells.

### BigQuery Table Setup

#### External Table (from GCS Parquet files)
```sql
CREATE OR REPLACE EXTERNAL TABLE `project.dataset.external_yellow_tripdata`
OPTIONS (
    format = 'PARQUET',
    uris = [
        'gs://your-bucket/yellow_tripdata_2024-01.parquet',
        'gs://your-bucket/yellow_tripdata_2024-02.parquet',
        'gs://your-bucket/yellow_tripdata_2024-03.parquet',
        'gs://your-bucket/yellow_tripdata_2024-04.parquet',
        'gs://your-bucket/yellow_tripdata_2024-05.parquet',
        'gs://your-bucket/yellow_tripdata_2024-06.parquet'
    ]
);
```

#### Materialized Table (NOT partitioned or clustered)
```sql
CREATE OR REPLACE TABLE `project.dataset.yellow_tripdata`
AS SELECT * FROM `project.dataset.external_yellow_tripdata`;
```

---

## Homework Questions and Solutions

### Question 1. Counting records
**What is count of records for the 2024 Yellow Taxi Data?**

```sql
-- Run this in BigQuery to count records
SELECT COUNT(*) as total_records
FROM `project.dataset.external_yellow_tripdata`
-- OR for materialized table:
SELECT COUNT(*) as total_records
FROM `project.dataset.yellow_tripdata`
```

**Answer: 20,332,093**

---

### Question 2. Data read estimation
**Write a query to count the distinct number of PULocationIDs for the entire dataset on both the tables. What is the estimated amount of data that will be read when this query is executed on the External Table and the Table?**

```sql
-- Query for External Table
SELECT COUNT(DISTINCT PULocationID) as unique_pickup_locations
FROM `project.dataset.external_yellow_tripdata`;

-- Query for Materialized Table
SELECT COUNT(DISTINCT PULocationID) as unique_pickup_locations
FROM `project.dataset.yellow_tripdata`;
```

**Answer: 18.82 MB for the External Table and 47.60 MB for the Materialized Table**

---

### Question 3. Understanding columnar storage
**Write a query to retrieve the PULocationID from the table (not the external table) in BigQuery. Now write a query to retrieve the PULocationID and DOLocationID on the same table.**

```sql
-- Query 1: Retrieve PULocationID only
SELECT PULocationID
FROM `project.dataset.yellow_tripdata`;

-- Query 2: Retrieve PULocationID and DOLocationID
SELECT PULocationID, DOLocationID
FROM `project.dataset.yellow_tripdata`;
```

**Why are the estimated number of Bytes different?**

**Answer:** BigQuery is a columnar database, and it only scans the specific columns requested in the query. Querying two columns (PULocationID, DOLocationID) requires reading more data than querying one column (PULocationID), leading to a higher estimated number of bytes processed.

---

### Question 4. Counting zero fare trips
**How many records have a fare_amount of 0?**

```sql
SELECT COUNT(*) as zero_fare_trips
FROM `project.dataset.yellow_tripdata`
WHERE fare_amount = 0;
```

**Answer: 8,333**

---

### Question 5. Partitioning and clustering
**What is the best strategy to make an optimized table in Big Query if your query will always filter based on tpep_dropoff_datetime and order results by VendorID?**

```sql
CREATE OR REPLACE TABLE `project.dataset.yellow_tripdata_partitioned_clustered`
PARTITION BY DATE(tpep_dropoff_datetime)
CLUSTER BY VendorID
AS SELECT * FROM `project.dataset.external_yellow_tripdata`;
```

**Answer: Partition by tpep_dropoff_datetime and Cluster on VendorID**

---

### Question 6. Partition benefits
**Write a query to retrieve the distinct VendorIDs between tpep_dropoff_datetime 2024-03-01 and 2024-03-15 (inclusive). Use the materialized table you created earlier in your from clause and note the estimated bytes. Now change the table in the from clause to the partitioned table you created for question 5 and note the estimated bytes processed.**

```sql
-- Query using Materialized Table (non-partitioned)
SELECT DISTINCT VendorID
FROM `project.dataset.yellow_tripdata`
WHERE DATE(tpep_dropoff_datetime) BETWEEN '2024-03-01' AND '2024-03-15';

-- Query using Partitioned Table
SELECT DISTINCT VendorID
FROM `project.dataset.yellow_tripdata_partitioned_clustered`
WHERE DATE(tpep_dropoff_datetime) BETWEEN '2024-03-01' AND '2024-03-15';
```

**Answer: 310.24 MB for non-partitioned table and 26.84 MB for the partitioned table**

---

### Question 7. External table storage
**Where is the data stored in the External Table you created?**

**Answer: GCP Bucket**

---

### Question 8. Clustering best practices
**It is best practice in Big Query to always cluster your data:**

**Answer: False**

Clustering should only be applied when you have specific use cases that benefit from it, such as:
- Queries with filter conditions on clustered columns
- Queries that sort by clustered columns
- Queries that join on clustered columns
- Tables larger than 1 GB (recommended threshold)

---

### Question 9. Understanding table scans
**Write a SELECT count(*) query FROM the materialized table you created. How many bytes does it estimate will be read? Why?**

```sql
SELECT COUNT(*) as total_count
FROM `project.dataset.yellow_tripdata`;
```

**Answer:** The estimated bytes read will be **0 MB** (or minimal bytes).

**Why?**
When running `SELECT COUNT(*)` on a table in BigQuery, it uses **metadata-only scanning** instead of scanning the actual table data. BigQuery maintains table metadata that includes row counts, so it can return the count without reading the actual column data. This is an optimization specific to `COUNT(*)` queries that aggregate all rows.

For `COUNT(column_name)`, it would scan the actual column data and show the estimated bytes accordingly.

---

## Summary of Answers

| Question | Answer |
|----------|--------|
| 1. Counting records | 20,332,093 |
| 2. Data read estimation | 18.82 MB (External) and 47.60 MB (Materialized) |
| 3. Columnar storage | BigQuery scans only requested columns |
| 4. Zero fare trips | 8,333 |
| 5. Partitioning/clustering | Partition by tpep_dropoff_datetime, Cluster on VendorID |
| 6. Partition benefits | 310.24 MB → 26.84 MB |
| 7. External table storage | GCP Bucket |
| 8. Clustering best practice | False |
| 9. Table scans | 0 MB (metadata-only for COUNT(*)) |

---

## Key BigQuery Concepts Demonstrated

### External Tables vs Materialized Tables
- **External Tables**: Reference data in GCS, no storage in BigQuery, pay only for queries
- **Materialized Tables**: Data stored in BigQuery, faster queries, separate storage costs

### Columnar Storage Benefits
- Only scanned columns are charged
- Compression is column-specific
- Better for analytical queries

### Partitioning Benefits
- Reduces data scanned for date-range queries
- Improves query performance
- Reduces costs for filtered queries

### Clustering Benefits
- Orders data within partitions
- Improves performance for filtered/sorted/joined queries
- Most effective on high-cardinality columns

---

## Verification Queries

### Check total records
```sql
SELECT COUNT(*) as total_records
FROM `project.dataset.yellow_tripdata`;
-- Expected: 20,332,093
```

### Check distinct PULocationIDs
```sql
SELECT COUNT(DISTINCT PULocationID) as unique_locations
FROM `project.dataset.yellow_tripdata`;
-- Expected: 265 (NYC taxi zones)
```

### Sample data preview
```sql
SELECT *
FROM `project.dataset.yellow_tripdata`
LIMIT 5;
```

---

## Troubleshooting

### Common Issues

1. **Authentication Errors**
   - Ensure `GOOGLE_APPLICATION_CREDENTIALS` is set
   - Or run: `gcloud auth application-default login`

2. **Upload Failures**
   - Check bucket permissions
   - Verify service account has GCS Admin role

3. **BigQuery Table Creation**
   - Ensure GCS files are accessible
   - Check project/dataset names are correct

### Required Permissions
- GCS Admin (for bucket operations)
- BigQuery Admin or BigQuery User + Storage Admin


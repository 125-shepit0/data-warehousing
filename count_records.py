"""
Script to count total records in 2024 Yellow Taxi Trip Records
Downloads Parquet files from NYC TLC and counts total rows
"""

import requests
import pandas as pd
from io import BytesIO

# NYC TLC Yellow Taxi Trip Records URLs (January - June 2024)
TAXI_DATA_URLS = {
    '2024-01': 'https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2024-01.parquet',
    '2024-02': 'https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2024-02.parquet',
    '2024-03': 'https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2024-03.parquet',
    '2024-04': 'https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2024-04.parquet',
    '2024-05': 'https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2024-05.parquet',
    '2024-06': 'https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2024-06.parquet',
}

def count_records_in_month(url: str, month: str) -> int:
    """Count records in a single month's Parquet file."""
    try:
        print(f"Downloading {month}...")
        response = requests.get(url, timeout=300)
        response.raise_for_status()
        
        # Read only row count without loading entire file
        df = pd.read_parquet(BytesIO(response.content))
        count = len(df)
        print(f"  {month}: {count:,} records")
        
        return count
    except Exception as e:
        print(f"  Error with {month}: {e}")
        return 0

def main():
    """Main function to count all records."""
    print("=" * 60)
    print("Counting 2024 Yellow Taxi Trip Records")
    print("=" * 60)
    
    total_count = 0
    
    for month, url in sorted(TAXI_DATA_URLS.items()):
        count = count_records_in_month(url, month)
        total_count += count
    
    print("=" * 60)
    print(f"TOTAL RECORDS (Jan-Jun 2024): {total_count:,}")
    print("=" * 60)
    
    # Compare with options
    print("\nComparing with provided options:")
    options = [65623, 840402, 20332093, 85431289]
    for opt in options:
        if opt == total_count:
            print(f"  ✓ {opt:,} - MATCHES!")
        elif abs(opt - total_count) < total_count * 0.01:
            print(f"  ~ {opt:,} - Close match")
        else:
            print(f"  ✗ {opt:,}")

if __name__ == "__main__":
    main()


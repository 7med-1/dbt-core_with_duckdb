import duckdb
import requests
from pathlib import Path

BASE_URL = "https://github.com/DataTalksClub/nyc-tlc-data/releases/download"

def download_and_convert_fhv(years=[2019]):
    data_dir = Path("data/fhv")
    data_dir.mkdir(parents=True, exist_ok=True)

    con = duckdb.connect("taxi_rides_ny.duckdb")
    con.execute("CREATE SCHEMA IF NOT EXISTS prod")

    for year in years:
        for month in range(1, 13):

            filename = f"fhv_tripdata_{year}-{month:02d}.csv.gz"
            url = f"{BASE_URL}/fhv/{filename}"

            local_csv = data_dir / filename
            local_parquet = data_dir / filename.replace(".csv.gz", ".parquet")

            if local_parquet.exists():
                print(f"Skipping {local_parquet.name}")
                continue

            try:
                print(f"Downloading {filename}...")
                response = requests.get(url, stream=True)
                response.raise_for_status()

                with open(local_csv, "wb") as f:
                    for chunk in response.iter_content(chunk_size=8192):
                        f.write(chunk)

                print(f"Converting {filename} to Parquet...")

                con.execute(f"""
                    COPY (
                        SELECT
                            dispatching_base_num,
                            pickup_datetime,
                            dropOff_datetime AS dropoff_datetime,
                            PUlocationID AS pickup_location_id,
                            DOlocationID AS dropoff_location_id,
                            SR_Flag,
                            Affiliated_base_number
                        FROM read_csv_auto('{local_csv}')
                    )
                    TO '{local_parquet}' (FORMAT PARQUET)
                """)

                local_csv.unlink()
                print(f"Done {local_parquet.name}")

            except Exception as e:
                print(f"Failed {filename}: {e}")

    print("Loading into DuckDB table...")

    con.execute("""
        CREATE OR REPLACE TABLE prod.fhv_tripdata AS
        SELECT *
        FROM read_parquet('data/fhv/*.parquet', union_by_name=true)
    """)

    con.close()
    print("FHV load complete!")

if __name__ == "__main__":
    download_and_convert_fhv()
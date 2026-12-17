"""Week 4: pre-processing pipeline for the green taxi data.

Load  ->  Parse types  ->  Drop bad rows  ->  Add columns  ->  Save

Build this after preprocessing.ipynb. Each function does one stage.
Replace each TODO with the steps you ran in the notebook.

Run from the w4 folder:  uv run python preprocessing.py
"""

from pathlib import Path

import numpy as np
import pandas as pd

vendor_labels = {1: "Creative Mobile Technologies", 2: "Curb Mobility", 6: "Myle Technologies", 7: "Helix"}
rate_labels = {1: "Standard rate", 2: "JFK", 3: "Newark", 4: "Nassau or Westchester",
               5: "Negotiated fare", 6: "Group ride", 99: "Null or unknown"}
payment_labels = {0: "Flex Fare trip", 1: "Credit card", 2: "Cash", 3: "No charge",
                  4: "Dispute", 5: "Unknown", 6: "Voided trip"}
trip_labels = {1: "Street-hail", 2: "Dispatch"}


def parse_types(df):
    """Give every column the right type (notebook sections 2 to 4).

    1. fare_amount: remove "$", then convert to numbers
    2. trip_distance: remove ",", then convert, leaving words blank
    3. the pickup and dropoff columns: convert to dates
    4. VendorID, RatecodeID, payment_type, trip_type: codes to categories
    5. store_and_fwd_flag to boolean, passenger_count to Int64
    """
    # TODO
    fare_amount_modified = (
        df["fare_amount"]
        .astype("string")
        .str.strip()
        .str.replace("$", "", regex=False)
        .str.replace(",", "", regex=False)
    )
    df["fare_amount"] = pd.to_numeric(fare_amount_modified, errors="coerce")

    trip_distance_modified = (
            df["trip_distance"]
            .astype("string")
            .str.strip()
            .str.replace(",", "", regex=False)
        )
    df["trip_distance"] = pd.to_numeric(trip_distance_modified, errors="coerce")

    df["lpep_pickup_datetime"] = pd.to_datetime(df["lpep_pickup_datetime"], format="%Y-%m-%d %H:%M:%S", errors="coerce")
    df["lpep_dropoff_datetime"] = pd.to_datetime(df["lpep_dropoff_datetime"], format="%Y-%m-%d %H:%M:%S", errors="coerce")

    df["VendorID"] = df["VendorID"].astype("Int64").map(vendor_labels).astype("category")
    df["RatecodeID"] = df["RatecodeID"].astype("Int64").map(rate_labels).astype("category")
    df["payment_type"] = df["payment_type"].astype("Int64").map(payment_labels).astype("category")
    df["trip_type"] = df["trip_type"].astype("Int64").map(trip_labels).astype("category")

    df["store_and_fwd_flag"] = df["store_and_fwd_flag"].map({"Y": True, "N": False}).astype("boolean")

    df["passenger_count"] = df["passenger_count"].astype("Int64")

    return df


def drop_bad_rows(df):
    """Remove rows that cannot be used (notebook sections 5 to 7).

    1. rows with a blank trip_distance
    2. identical rows
    3. both rows of each pair that shares the key
    4. negative fares
    5. pickups outside July to September 2026
    """
    # TODO
    # 1
    df = df.dropna(subset=["trip_distance"])

    #2
    df.drop_duplicates()

    #3
    keys = ["VendorID", "lpep_pickup_datetime", "lpep_dropoff_datetime", "PULocationID", "DOLocationID"]
    duplicated_keys = df.duplicated(subset=keys, keep=False)
    df = df[~duplicated_keys]

    #4
    df = df[df["fare_amount"] >= 0]

    #5 
    start = pd.Timestamp("2026-07-01")
    end = pd.Timestamp("2026-10-01")

    df = df[
        (df["lpep_pickup_datetime"] >= start) &
        (df["lpep_pickup_datetime"] < end)
    ]
    return df


def add_columns(df):
    """Add duration_min (section 3) and is_outlier for fares (section 8)."""
    # TODO
    df["duration_min"] = (df["lpep_dropoff_datetime"] - df["lpep_pickup_datetime"]).dt.total_seconds() / 60

    q1 = df["fare_amount"].quantile(0.25)
    q3 = df["fare_amount"].quantile(0.75)
    iqr = q3 - q1

    # 3. Calculate lower and upper boundaries
    low = q1 - 1.5 * iqr
    high = q3 + 1.5 * iqr

    # 4. Identify outliers
    df["is_outlier"] = (
        (df["fare_amount"] < low) |
        (df["fare_amount"] > high)
    )

    return df


def clean_zones(zones):
    """Clean the zone lookup (notebook section 9).

    1. Borough: strip, title case, fix the three wrong names
    2. Zone: strip, title case, repair the airports and 's
    3. service_zone: strip
    4. "N/A" and "Unknown" become blanks
    5. one row for each LocationID
    """
    # TODO
    zones["Borough"] = zones["Borough"].str.strip().str.title().replace({"Manhatan" : "Manhattan", "Brookyln" : "Brooklyn", "Ewr" : "EWR"})

    zones["Zone"] = zones["Zone"].str.strip().str.title().str.replace("'S", "'s")
    zones["service_zone"] = zones["service_zone"].str.strip()
    zones = zones.replace(["N/A", "Unknown"], np.nan)
    zones = zones.drop_duplicates(subset=["LocationID"], keep="first")
    return zones


def save(df, zones):
    """Save both tables in data/processed (notebook sections 9 and 10).

    green_2026_q3_clean.parquet and zones_clean.csv
    """
    Path("data/processed").mkdir(parents=True, exist_ok=True)   # make the folder
    # TODO
    zones.to_csv("data/processed/zones_clean.csv", index=False)
    df.to_parquet("data/processed/green_2026_q3_clean.parquet", index=False)


def main():
    """Connect the stages."""
    df = pd.read_csv("data/green_2026_q3_raw.csv", low_memory=False)
    zones = pd.read_csv("data/taxi_zone_lookup_raw.csv")
    rows_read = len(df)

    df = parse_types(df)
    df = drop_bad_rows(df)
    df = add_columns(df)
    zones = clean_zones(zones)
    save(df, zones)

    print("trips:", rows_read, "->", len(df))
    print("zones:", len(zones))


if __name__ == "__main__":
    main()

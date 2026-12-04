"""Download the NYC green taxi files for July to September 2026 into data/raw/.

Run from the w3 folder:  python get_tlc_data.py
Files that already exist are skipped, so running it again is safe.
"""

from pathlib import Path
from urllib.request import urlretrieve

BASE_URL = "https://d37ci6vzurychx.cloudfront.net/trip-data"
MONTHS = ["2026-07", "2026-08", "2026-09"]


def main():
    raw = Path("data/raw")
    raw.mkdir(parents=True, exist_ok=True)

    for month in MONTHS:
        name = f"green_tripdata_{month}.parquet"
        target = raw / name
        if target.exists():
            print(f"skip   {name} (already downloaded)")
            continue

        part = raw / (name + ".part")
        print(f"fetch  {name}")
        urlretrieve(f"{BASE_URL}/{name}", part)
        part.rename(target)

    print("done")


if __name__ == "__main__":
    main()

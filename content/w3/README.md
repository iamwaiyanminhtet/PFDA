# Week 3: Data collection and ingestion pipeline

```
Download  ->  Ingest  ->  Validate  ->  Preprocess  ->  Store
```

Full instructions are in `lab_brief.md`. Open a terminal in this folder (`w3`) and run every command from here.

## Step 1: add the packages

In each new terminal, first activate the project environment:

```
source ../../.venv/bin/activate
```

The packages this week needs are added with uv:

```
uv add pyarrow sqlalchemy "psycopg[binary]"
```

`pyarrow` reads and writes parquet files. `sqlalchemy` and `psycopg` connect Python to the database. `uv` installs them and records them in `pyproject.toml` and `uv.lock`. Open both files and find the new lines. Then restart the notebook kernel.

## Step 2: download the data

```
python get_tlc_data.py
```

## Files

| File | Role |
| --- | --- |
| `get_tlc_data.py` | Given. Downloads the three parquet files into `data/raw/` |
| `schema.py` | Given. The 20 column names in the data dictionary and the type of each |
| `helpers.py` | Given. Checks for missing values and duplicates, and the database code |
| `sandbox.ipynb` | Given. Part A shows each stage; Part B checks your pipeline |
| `pipeline.py` | You write `ingest`, `validate`, `preprocess` and `main()`. `store` is given |

The finished work is `python pipeline.py`, run from this folder.

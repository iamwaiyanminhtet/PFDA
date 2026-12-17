# Week 4 — Lab Brief 4: Pre-processing

## Preface

Last week you collected the green taxi data and saved it. This week you make it fit to use. You work in two stages: first you try each step in a notebook, then you put the steps that work into a script, `preprocessing.py`, and run it on the whole file.

Building new columns to answer questions is week 5 work, and so is handling missing values. The lab is T3: 120 minutes.

## Learning outcomes

- Read a CSV file and explain why its columns need type conversion
- Convert text to numbers and dates, and codes to labelled categories
- Drop rows with a stated rule, counting before and after
- Find duplicates on all columns and on a key
- Remove invalid values, flag outliers and clean text
- Turn the steps into a pipeline script and run it

## Before the lab

- Check that the `w4/` folder holds the files below.
- Read the lecture notes on variable types and measurement scales.

### Files in w4

| File | Role | What it holds |
| --- | --- | --- |
| `preprocessing.ipynb` | Work here first | Explanations, worked examples and your turn cells |
| `preprocessing.py` | Work here second | The pipeline skeleton you complete |
| `data/green_2026_q3_raw.csv` | Input | Last week's trips as CSV, with problems added on purpose |
| `data/taxi_zone_lookup_raw.csv` | Input | Borough and name of each location ID, with text problems added |
| `data/processed/` | Output | Created when you run the notebook or the script |

### Codes in the data dictionary

| Column | Codes |
| --- | --- |
| `RatecodeID` | 1 Standard rate, 2 JFK, 3 Newark, 4 Nassau or Westchester, 5 Negotiated fare, 6 Group ride, 99 Null or unknown |
| `payment_type` | 0 Flex Fare trip, 1 Credit card, 2 Cash, 3 No charge, 4 Dispute, 5 Unknown, 6 Voided trip |
| `trip_type` | 1 Street-hail, 2 Dispatch |
| `VendorID` | 1 Creative Mobile Technologies, 2 Curb Mobility, 6 Myle Technologies, 7 Helix |

## Key syntax

A result is kept only if you store it: `df = df.drop_duplicates()`.

### Reading and converting

| Code | What it does |
| --- | --- |
| `pd.read_csv(path)` | Reads a CSV file into a table |
| `df.dtypes` | Shows the type of every column |
| `pd.to_numeric(s, errors="coerce")` | Text to numbers; what cannot be read becomes blank |
| `pd.to_datetime(s, format="%d/%m/%Y")` | Text to dates; `format` says how the text is written |
| `s.astype("Int64")` | Changes the type of a column |
| `s.map(dictionary)` | Replaces each value using a dictionary |

### Dropping rows

| Code | What it does |
| --- | --- |
| `mask = df["c"] < 0` | True or False for every row |
| `mask.sum()` | Counts the True values |
| `df[~mask]` | Keeps the rows where the mask is False; `~` means not |
| `(a) \| (b)`, `(a) & (b)` | Either condition, both conditions; each in brackets |
| `df.dropna(subset=["c"])` | Drops rows that are blank in column `c` |

### Duplicates

| Code | What it does |
| --- | --- |
| `df.duplicated()` | True for a row that repeats an earlier row in every column |
| `subset=key` | Compare only the columns listed in `key` |
| `keep="first"`, `keep="last"` | Do not mark the first (or last) copy |
| `keep=False` | Mark every copy |
| `df.drop_duplicates(...)` | Removes the marked rows; takes the same arguments |

### Text

| Code | What it does |
| --- | --- |
| `s.str.strip()` | Removes spaces at both ends |
| `s.str.title()` | Capital letter at the start of each word |
| `s.replace({"old": "new"})` | Changes a whole value |
| `s.str.replace("old", "new")` | Changes text inside a value |

## Instructions

Work through `preprocessing.ipynb` in order. Run each cell with Shift+Enter and read the text above it. Cells that begin with `# YOUR TURN` are yours; complete each one before moving on.

### Part 1: Load

- Read the CSV file and look at `head()`, `shape` and `dtypes`.
- Name the columns whose type is wrong.

### Part 2: Text to numbers

- Follow the example that converts `fare_amount`.
- Your turn: convert `trip_distance`.

### Part 3: Text to dates

- Follow the example that converts the pickup time.
- Your turn: convert the dropoff time.
- Run the cells that use the dates, including `duration_min`.

### Part 4: Codes to categories

- Run the three steps on `payment_type` one at a time, then the chained line.
- Your turn: convert `trip_type`, then `passenger_count`.

### Part 5: Dropping rows

- Practise masks on the small `orders` table.
- Drop the trips whose distance could not be read.

### Part 6: Duplicates

- Read the table that compares the three `keep` options.
- Drop the identical trips.
- Look at the trips that share a key. Your turn: drop both rows of every pair.

### Part 7: Invalid values

- Drop the negative fares.
- Your turn: drop the pickups outside July to September 2026.

### Part 8: Outliers

- Follow the IQR rule on `fare_amount` and flag the outliers.
- Your turn: count the outliers in `trip_distance`.

### Part 9: Text

- Practise on the four `names`.
- Clean the zone lookup. Your turn: fix the wrong borough names, clean `Zone` and keep one row for each `LocationID`.

### Part 10: Save

- Save the trips as parquet and check that the types survived.

### Part 11: Build the pipeline

A notebook is for trying things out. A script runs the same steps the same way every time.

- Open `preprocessing.py`. Each function lists the steps it must do.
- Replace each `# TODO` with code from the notebook. Keep the `return` line.
- Leave `main()` as it is. It already reads the two files.
- Copy only the cells that change the data. Cells that only look, such as `head()`, `len()` or the small practice tables, stay in the notebook.
- Open a terminal in `w4/` and run `uv run python preprocessing.py`. Run it after each function to catch errors early.
- A finished script prints `trips: 128815 -> 127686` and `zones: 265`.

## Self-study

Python for Data Analysis, 3rd edition, by Wes McKinney (free web version): [chapter 7, Data Cleaning and Preparation](https://wesmckinney.com/book/data-cleaning), sections 7.2, 7.4 and 7.5.

## Common errors

For errors not listed, ask the lecturer or debug responsibly with AI.

| Where | Error or symptom | Resolution |
| --- | --- | --- |
| Part 1 | `FileNotFoundError` | The notebook or terminal is not in `w4/`, or `data/` was not unzipped |
| Parts 2 to 4 | An error when a conversion cell is run a second time | The column is already converted; run the notebook again from the top |
| Part 3 | `cannot subtract DatetimeArray from ndarray` | The dropoff time is still text; complete the your turn cell above |
| Part 7 | `The truth value of a Series is ambiguous` | Use `\|` and `&` with brackets, not `or` and `and` |
| Any | A step had no effect | The result was not stored: `df = ...` |
| Part 11 | `trips:` shows the same number twice | `drop_bad_rows` is still empty, or its result is not returned |

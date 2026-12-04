# Week 3, Lab Brief 3: Data Collection and Ingestion Pipeline

## Preface

A data pipeline moves data from its source to storage in a fixed order of stages. This week you build a small pipeline for three months of NYC green taxi data (July to September 2026). It is a simple model of what a company would run: the same stages, at a much smaller scale. Focus on what each stage is for and how the stages connect.

```
Download  ->  Ingest  ->  Validate  ->  Preprocess  ->  Store
```

| Stage | What happens | Where it is done |
| --- | --- | --- |
| Download | Fetch the three monthly files | `get_tlc_data.py` (given) |
| Ingest | Read one file into a DataFrame | `ingest()` |
| Validate | Check that the expected columns are there | `validate()` |
| Preprocess | Combine the files and remove duplicate rows | `preprocess()` |
| Store | Save the table to files and to a database | `store()` |

In `pipeline.py` you write `ingest()`, `validate()` and `preprocess()`, then connect the stages in `main()`. `store()` is given. The lab is 90 minutes in your Codespace, followed by 30 minutes of questions and answers. Work in the `w3` folder (`content/w3`): open a terminal in it and run every command from there.

## Learning outcomes

- Name the stages of a data pipeline, in order, and say what each one does
- Ingest parquet files and validate their columns against a data dictionary
- Preprocess by combining files and removing duplicate rows
- Find values that do not make sense and decide what to do about them
- Connect the stages into one script that runs from start to end
- Store a table as parquet, CSV and a database table, and say how they differ
- Add packages to the project with uv

## Before the lab

- Open your Codespace. Confirm that `w3` holds `get_tlc_data.py`, `schema.py`, `helpers.py`, `pipeline.py` and `sandbox.ipynb`.
- Read the pre-class brief on Moodle: parquet, a data dictionary, and what a database table is.

### Files in w3

| File | Role | What it holds |
| --- | --- | --- |
| `get_tlc_data.py` | Given | Downloads the three files into `data/raw/` |
| `schema.py` | Given | `SCHEMA`: the 20 column names in the data dictionary and the type of each |
| `helpers.py` | Given | `check_missing(df)`, `check_duplicates(df)` and the database code |
| `sandbox.ipynb` | Given | Part A shows each stage; Part B checks your functions |
| `pipeline.py` | You complete it | `ingest()`, `validate()`, `preprocess()` and `main()` are yours; `store()` is given |

### Key syntax

| Pattern | Meaning |
| --- | --- |
| `uv add name` | Install a package and record it in `pyproject.toml` and `uv.lock` |
| `def name(x):` then `return result` | Define a function and give its result back |
| `result = name(value)` | Call a function and keep what it returns |
| `pd.read_parquet(path)` | Read a parquet file into a DataFrame |
| `Path(path).name` | The file name without the folders |
| `df["new"] = value` | Add a column |
| `for item in items:` | Repeat the indented lines for each item |
| `if item not in df.columns:` | True when the DataFrame has no column of that name |
| `items.append(item)` | Add one item to the end of a list |
| `if items:` | True when the list is not empty |
| `continue` | Skip to the next turn of a loop |
| `pd.concat(frames, ignore_index=True)` | Stack a list of DataFrames into one |
| `df.drop_duplicates()` | Remove rows that repeat an earlier row |
| `df.to_parquet(path, index=False)` | Save a DataFrame as parquet |
| `df.to_csv(path, index=False)` | Save a DataFrame as CSV |
| `series.between(start, end)` | `True` where a value is from `start` to `end` |
| `mask.sum()` | Count the `True` values |
| `series.min()` | The smallest value, or the earliest date |

### Using the notebook

- Run Part A of `sandbox.ipynb` before you write any code. It shows what each stage does on one file.
- Your code goes in `pipeline.py`. Part B imports it, so you can test one function at a time.
- Run the Setup cell once. After you save `pipeline.py`, the notebook uses the new version on the next run.
- Run the `import pipeline` cell once before the first check.
- The finished work is `python pipeline.py`, run from the terminal in `w3`.

## Instructions

Read the steps of each task and try to write the code before you look at the code under them. The lab debrief with solutions is released at the end of the week, so try every task first. Tasks you do not finish in the lab become homework.

### Part 1: Set up and download

**Task 1.1: Add the packages.**

- Open a terminal in `w3` and run `source ../../.venv/bin/activate`. This lets `python` use the project's packages. Run it again in each new terminal.
- Run `uv add pyarrow sqlalchemy "psycopg[binary]"`.
- `pyarrow` reads and writes parquet files. `sqlalchemy` and `psycopg` connect Python to the database.
- Open `pyproject.toml` and `uv.lock` in the project's top folder and find the new lines.

**Task 1.2: Download the data.**

- In the terminal, run `python get_tlc_data.py`.
- Check that `data/raw/` holds the July, August and September files.

### Part 2: Walk through the stages

**Task 2.1: Run Part A of the notebook.**

- Open `sandbox.ipynb`, choose the `.venv` kernel and run the Setup cell. Restart the kernel first if the notebook was already open.
- Run the Part A cells one at a time and read the text between them.
- Which columns are in the file but not in the dictionary? Do the types match?

**Task 2.2: Read the skeleton.**

- Open `pipeline.py`. Find the four stage functions and `main()`. Three functions are empty; `store()` is already written.
- Write each function's code under its comment line, indented by four spaces. Do not change the `def` line.
- The names in the brackets of the `def` line, such as `path`, are the values the function receives. Use those names in your code.
- Each function you write ends with `return`, which gives the result back.
- Parts 3 to 7 show the code. Type it yourself rather than pasting it, and say what each line does. In Part 9 you write your own.

### Part 3: Ingest

**Task 3.1: Write `ingest(path)`.**

- Read the parquet file at `path` and keep the DataFrame in a variable, such as `df`.
- Add a column `source_file` that holds the file name. `Path(path).name` gives the file name without the folders.
- Return the DataFrame.

Code:

```python
def ingest(path):
    """Stage 1, Ingest: read one file into a DataFrame."""
    df = pd.read_parquet(path)
    df["source_file"] = Path(path).name
    return df
```

**Task 3.2: Test it.**

- Save `pipeline.py` and run the Ingest check in Part B.
- The result has 23 columns: the 22 in the file and `source_file`.

### Part 4: Validate

**Task 4.1: Write `validate(df, schema)`.**

- Return a list of the column names that are in `schema` but not in `df.columns`.
- Start with an empty list. Loop over `schema`, which gives one column name at a time. If a name is not in `df.columns`, add it to the list.
- Put `return` after the loop, lined up with `for`, so that every name is checked first.
- An empty list means the file passes. Extra columns do not make it fail.

Code:

```python
def validate(df, schema):
    """Stage 2, Validate: list the columns in schema that df does not have."""
    missing = []
    for name in schema:
        if name not in df.columns:
            missing.append(name)
    return missing
```

**Task 4.2: Test it.**

- Run the Validate check in Part B. Expect an empty list, then a list naming the dropped column.

### Part 5: Preprocess

**Task 5.1: Write `preprocess(frames)`.**

- `frames` is a list of DataFrames, one for each file.
- Combine them with `pd.concat(frames, ignore_index=True)`.
- `frames` is already a list, so pass it to `pd.concat` as it is.
- Remove duplicate rows with `drop_duplicates()`. It returns a new table, so keep or return that result.
- Return the table.

Code:

```python
def preprocess(frames):
    """Stage 3, Preprocess: make one table from the files."""
    merged = pd.concat(frames, ignore_index=True)
    return merged.drop_duplicates()
```

**Task 5.2: Test it.**

- Run the Preprocess check in Part B. The same three rows go in twice, so 3 should come out.
- Missing values stay as they are this week. You deal with them in week 4.

### Part 6: Store

**Task 6.1: Read `store(df)`.**

- This function is given. It creates `data/processed/`, saves the table as parquet and as CSV, then calls `save_to_database(df)`.
- You do not need to remember how the database is set up.

### Part 7: Connect the stages

This part shows the structure of the whole pipeline. In `main()`, lines inside the loop are indented by eight spaces, lines inside an `if` in the loop by twelve, and lines after the loop go back to four.

**Task 7.1: Ingest and validate each file.**

- In the loop in `main()`, replace `pass`. The loop already gives you `path`, one file at a time.
- Call `ingest` with `path` and keep the result in `df`. Then call `validate` with `df` and `SCHEMA` and keep the result in `missing`.
- If `missing` is not empty, print the file name (`path.name`) and `missing`, then `continue` to the next file.

**Task 7.2: Check and keep each file that passes.**

- Print the file name, the number of rows, `check_missing(df)` and `check_duplicates(df)`.
- Append the DataFrame to `frames`.

**Task 7.3: Preprocess and store.**

- After the loop, call `preprocess(frames)` and keep the result in `merged`.
- Print the number of rows in `merged`, then call `store(merged)`.

Code for Tasks 7.1 to 7.3:

```python
def main():
    """Connect the stages."""
    frames = []

    for path in sorted(Path("data/raw").glob("*.parquet")):
        df = ingest(path)
        missing = validate(df, SCHEMA)
        if missing:
            print(path.name, "skipped, missing:", missing)
            continue
        print(path.name, len(df), "rows,", check_missing(df), "missing values,",
              check_duplicates(df), "duplicates")
        frames.append(df)

    merged = preprocess(frames)
    print("merged", len(merged), "rows")
    store(merged)
```

**Task 7.4: Run the pipeline.**

- In the terminal, run `python pipeline.py`. You should see one line for each file, then the total.

### Part 8: Check what was stored

**Task 8.1: Compare the files.**

- Run the Store cells in Part B. Which file is smaller? Which one remembers that the column holds dates?

**Task 8.2: Check the database.**

- Run the Database check cell. The count should equal the number of rows in the parquet file.
- Optional: run the next cell. It answers a descriptive question from the lecture: how many trips used each payment type. The data dictionary explains the codes. "Why do some trips show a tip of zero?" is a diagnostic question: the data dictionary says that cash tips are not recorded.

### Part 9: Your own check

**Task 9.1: Are all the trips really from July to September?**

- Work in the "Your turn" cell at the end of the notebook. Use `merged` from the Store cells.
- Count the pickups in `lpep_pickup_datetime` that fall outside July to September 2026.
- Find the earliest pickup in the column.
- Write dates as text, such as `"2026-07-01"`. Use `"2026-10-01"` as the end date so that all of 30 September is included.
- The key syntax table has what you need: `between`, `sum`, `len` and `min`.

**Task 9.2: Decide.**

- Would you drop, fix or keep these rows? Write one sentence that says why.

### Part 10: Recap

You should take away three things: the order of the stages, what ingestion does, and what preprocessing does. Be ready to answer these:

- What are the stages of the pipeline, in order?
- What happens at the ingest stage?
- What happens at the preprocess stage?
- Why do we validate the files before combining them?
- Why does parquet keep data types when CSV does not?
- When would you use a database instead of a file?

**Exit question:** think of a dataset you will work with. Write one line for each stage: ingest, validate, preprocess and store.

## What changes in a company

Your pipeline has the same shape as a basic company pipeline. A company would usually add:

- **Scheduling:** the pipeline runs automatically, for example every month, using a tool such as Airflow.
- **Incremental loading:** only new data is added, instead of replacing the whole table.
- **Stronger checks:** types and values are checked as well as column names.
- **Monitoring:** logs and alerts show when something fails.
- **Cloud storage:** data is kept in a data lake or data warehouse instead of local files and one database.

## Common errors

For errors not listed, ask the lecturer or debug responsibly with AI.

| Task | Error or symptom | Resolution |
| --- | --- | --- |
| 1.1 | `uv: command not found` | The Codespace setup has not finished. Wait for it, then open a new terminal |
| 1.1, any | `ModuleNotFoundError: No module named 'sqlalchemy'` (or `'psycopg'`) | Run the `uv add` command in Task 1.1, choose the `.venv` kernel and restart it |
| 2.1, any | `Missing optional dependency 'pyarrow'` | Run the `uv add` command in Task 1.1 and restart the kernel |
| 1.2 | The download times out or shows `HTTPError` | Check the connection and run `python get_tlc_data.py` again. Finished files are skipped |
| 2.1 | `FileNotFoundError` for `green_tripdata_2026-07.parquet` | Run Task 1.2 first |
| Any | `ModuleNotFoundError: No module named 'pandas'` in the terminal | The terminal is not using `.venv`. Run `source ../../.venv/bin/activate` in `w3` |
| Any | `ModuleNotFoundError: No module named 'schema'` (or `'helpers'`, `'pipeline'`) | Open the terminal in `w3` and keep the files together |
| 3 to 5 | The notebook still shows the old code | Save `pipeline.py` and run the Setup cell. If it still fails, restart the kernel |
| 3 to 5 | A check prints `None` or shows an error that mentions `NoneType` | The function has no `return` line yet, or the file is not saved |
| 3 to 7 | `IndentationError` | Line up the code with spaces: four inside a function, eight inside a loop, twelve inside an `if` in a loop |
| 3 to 7 | `SyntaxError` on a `for` or `if` line | Add the colon `:` at the end of the line |
| 4.2 | The dropped column is not listed, or the check prints `None` | `return` is inside the loop or the `if`. Move it after the loop, lined up with `for` |
| 5.2 | The check prints 6 instead of 3 | Return the result of `drop_duplicates()`, not the combined table |
| 4.2 | `KeyError` naming a column | Column names are case sensitive. Copy the name from `df.columns` |
| 7.4 | `python pipeline.py` prints nothing | The loop in `main()` still holds only `pass` |
| 7.4 | `ValueError: No objects to concatenate` | `frames` is empty. Check that you ran the download, you are in `w3`, and you append each file that passes |
| 7.4 | `psycopg.OperationalError: connection refused` | The database is not ready yet. Wait a minute and run again |
| 8.1 | `FileNotFoundError` for a file in `data/processed/` | Run `python pipeline.py` first |
| Any | `import pipeline` in the notebook starts the whole pipeline | Keep the work inside `main()`, under `if __name__ == "__main__":` |

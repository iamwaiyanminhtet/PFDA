# Week 2 — Lab Brief 2: R to Python with pandas

## Preface

Last week you worked in R. This week you do the same work in Python with pandas, a library for tables, including categories and missing values. You work in a Codespace, a ready-made coding environment in your browser. The lab is T1 session B; the homework is ten pandas questions on the NYC green taxi data.

## Learning outcomes

- Translate the week 1 R tasks into pandas using the R-to-pandas map
- Build a data frame by hand from Python dictionaries
- Work with arrays, categories, means and missing values in pandas
- Homework: answer ten questions about the July 2026 green taxi data with pandas

## GitHub Codespaces

- Open the Codespaces template link on the week 2 Moodle page and create your codespace. The first start takes a few minutes; wait for the Explorer to appear.
- Read the week 2 brief on Moodle: the R-to-pandas map and the OSEMN overview.

## The R-to-pandas map

`pd` is pandas and `np` is NumPy; both are imported in the first cell. A method follows the object with a dot, as in `x.sum()`.

| R | pandas | Note |
| --- | --- | --- |
| `x <- value` | `x = value` | `=` stores a value; `==` tests |
| `c(7.4, 8.1)` | `np.array([7.4, 8.1])` | An array holds one type, like a vector |
| `class(x)` | `type(x)`, `x.dtype` | `dtype` is the type of an array or column |
| `length(x)` | `len(x)` |  |
| `sum(x)` | `x.sum()` |  |
| `read.csv("f")` | `pd.read_csv("f")` |  |
| `data.frame(a = c(1, 2))` | `pd.DataFrame({"a": [1, 2]})` | A dictionary of lists; a list of dictionaries also works |
| `dim(df)` | `df.shape` | No brackets; rows first |
| `str(df)` | `df.info()` |  |
| `head(df)` | `df.head()` |  |
| `df$col` | `df["col"]` | One column |
| `df[3, 5]` | `df.iloc[2, 4]` | pandas counts from 0 |
| `df[3, ]` | `df.iloc[2]` |  |
| `df[1:2, c("a", "b")]` | `df.loc[0:1, ["a", "b"]]` | `loc` includes both ends |
| `unique(x)` | `x.unique()` |  |
| `length(unique(x))` | `x.nunique()` |  |
| `factor(x, levels = v)` | `pd.Categorical(x, categories=v, ordered=True)` | Part 6 |
| `mean(x, na.rm = TRUE)` | `x.mean()` | pandas skips missing values by default |
| `NA` | `np.nan` | Shown as NaN |
| `is.na(x)` | `x.isna()` |  |
| `NULL` | `None` | A column that does not exist raises `KeyError` |
| `subset(df, cond)` | `df[cond]` or `df.loc[cond, cols]` | Columns need quotes and the data frame name |
| `rbind(a, b)` | `pd.concat([a, b], ignore_index=True)` |  |
| `ifelse(cond, a, b)` | `np.where(cond, a, b)` |  |
| `df$new <- value` | `df["new"] = value` |  |
| `write.csv(df, "f", row.names = FALSE)` | `df.to_csv("f", index=False)` |  |
| `TRUE`, `FALSE` | `True`, `False` |  |

## Instructions

Work in `lab2_pandas.ipynb`, one cell per task, and run each cell with Shift+Enter before moving on. The notebook is in the `w2` folder and the practice files are in the `data` folder beside it. The lab debrief with solutions is released at the end of the week, so try every task first.

### Part 1: Setup

**Task 1.1: Open the notebook.**

- In the Explorer, open `lab2_pandas.ipynb`. If it asks for a kernel, choose the `.venv` environment.

**Task 1.2: Import the libraries.**

- In the first cell, run:

```
import pandas as pd
import numpy as np
```

- `import` loads a library; `as pd` gives it a short name. Run this cell again whenever you restart the kernel.

**Task 1.3: Find your R scripts.**

- Open the `w1` folder in the Explorer. It holds the three week 1 scripts: `0_vectors.r`, `1_dataframes.r` and `2_transform.r`.

### Part 2: CSV files and data frames

A pandas DataFrame is R's data frame. This part repeats Part 3 of the week 1 lab on `data/movies.csv`.

**Task 2.1: Read the file.**

- Run `movies = pd.read_csv("data/movies.csv")`, then `movies`.
- `read_csv()` reads the header row for the column names without being told.

**Task 2.2: Describe the data frame.**

- Run `type(movies)`, `movies.shape` and `movies.info()`.
- `shape` gives rows, then columns. `info()` lists each column with its type.

**Task 2.3: Pick out a column.**

- Run `movies["rating"]`, `movies["title"]` and `movies["minutes"].sum()`.
- Square brackets with a quoted name pick one column, as `$` did in R. Column names are case sensitive.

**Task 2.4: Pick out values by position and by label.**

- Run `movies.iloc[2, 4]`, `movies.iloc[2]`, `movies["genre"]` and `movies.loc[0:1, ["title", "rating"]]`.
- `iloc` picks by position and counts from 0, so R's `movies[3, 5]` is `iloc[2, 4]`. `loc` picks by label and includes both ends, so `0:1` gives two rows.

**Task 2.5: Add a column.**

- Run `movies["hours"] = movies["minutes"] / 60`, then `movies`.
- Assigning to a new column name creates the column.

**Task 2.6: Save the data frame to a CSV file.**

- Run `movies.to_csv("movies_hours.csv", index=False)` and open the new file in the Explorer.
- `index=False` leaves out the row-number column, as `row.names = FALSE` did.

### Part 3: Data from a web address

This part repeats Part 4 of the week 1 lab.

**Task 3.1: Read data from a web address.**

- Run:

```
url = "https://drive.google.com/uc?id=107Sqmt1sk6oGcKL_TwNVqz5wMJBavsoq&export=download"
products = pd.read_csv(url)
print(products.head())
print(products.shape)
products.info()
```

- `read_csv()` accepts a web address in place of a file name. The products table has 100 rows.

**Task 3.2: Read the student data and list the distinct values of a column.**

- Run:

```
students = pd.read_csv("data/student_metrics.csv")
print(students.shape)
students.info()
```

- Run `students["Department"].unique()`, `students["Hometown"].unique()` and `students["Department"].nunique()`.
- `nunique()` counts the distinct values, as `length(unique(x))` did.

### Part 4: Selecting, combining and creating data

This part repeats Part 6 of the week 1 lab.

**Task 4.1: Select rows and columns.**

```
cse = students[students["Department"] == "Computer Science and Engineering"]
cse.shape
top = students.loc[students["Overall"] >= 3.5, ["Department", "Overall"]]
top.shape
```

- The condition gives True or False for every row, and only the True rows are kept. `loc` takes rows first, then columns. Unlike `subset()`, column names need quotes and the data frame name. `==` tests; a single `=` does not.

**Task 4.2: Build a second data frame by hand.**

A dictionary stores values under keys, written `{"key": value}`. Copy the cell below and run it. It holds five Business Administration students as a list of dictionaries, one dictionary per student, and turns the list into a data frame:

```
ba_rows = [
    {"Department": "Business Administration", "Gender": "Male", "HSC": 4.17, "SSC": 4.84, "Income": "Low (Below 15,000)", "Hometown": "Village", "Computer": 3, "Preparation": "More than 3 Hours", "Gaming": "0-1 Hour", "Attendance": "80%-100%", "Job": "No", "English": 3, "Extra": "Yes", "Semester": "6th", "Last": 3.22, "Overall": 3.35},
    {"Department": "Business Administration", "Gender": "Female", "HSC": 4.92, "SSC": 5, "Income": "Upper middle (30,000-50,000)", "Hometown": "City", "Computer": 3, "Preparation": "0-1 Hour", "Gaming": "0-1 Hour", "Attendance": "80%-100%", "Job": "No", "English": 3, "Extra": "Yes", "Semester": "7th", "Last": 3.467, "Overall": 3.467},
    {"Department": "Business Administration", "Gender": "Male", "HSC": 5, "SSC": 4.83, "Income": "Lower middle (15,000-30,000)", "Hometown": "Village", "Computer": 3, "Preparation": "0-1 Hour", "Gaming": "More than 3 Hours", "Attendance": "80%-100%", "Job": "No", "English": 4, "Extra": "Yes", "Semester": "3rd", "Last": 4, "Overall": 3.72},
    {"Department": "Business Administration", "Gender": "Male", "HSC": 4, "SSC": 4.5, "Income": "High (Above 50,000)", "Hometown": "City", "Computer": 5, "Preparation": "More than 3 Hours", "Gaming": "More than 3 Hours", "Attendance": "80%-100%", "Job": "No", "English": 5, "Extra": "Yes", "Semester": "4th", "Last": 3.8, "Overall": 3.75},
    {"Department": "Business Administration", "Gender": "Female", "HSC": 2.19, "SSC": 3.17, "Income": "Lower middle (15,000-30,000)", "Hometown": "Village", "Computer": 3, "Preparation": "0-1 Hour", "Gaming": "2-3 Hours", "Attendance": "80%-100%", "Job": "No", "English": 3, "Extra": "Yes", "Semester": "4th", "Last": 3.94, "Overall": 3.94},
]
ba = pd.DataFrame(ba_rows)
ba.shape
ba["Department"].unique()
list(students.columns) == list(ba.columns)
```

- `pd.DataFrame()` takes the list: each dictionary becomes a row, and the keys become the column names. `True` means the columns match the first data frame.
- The same five students also fit in one dictionary of lists, one list per column. It is shorter to write, and it has the shape of the R code from week 1. Copy and run:

```
ba_cols = {
    "Department": ["Business Administration", "Business Administration", "Business Administration", "Business Administration", "Business Administration"],
    "Gender": ["Male", "Female", "Male", "Male", "Female"],
    "HSC": [4.17, 4.92, 5, 4, 2.19],
    "SSC": [4.84, 5, 4.83, 4.5, 3.17],
    "Income": ["Low (Below 15,000)", "Upper middle (30,000-50,000)", "Lower middle (15,000-30,000)", "High (Above 50,000)", "Lower middle (15,000-30,000)"],
    "Hometown": ["Village", "City", "Village", "City", "Village"],
    "Computer": [3, 3, 3, 5, 3],
    "Preparation": ["More than 3 Hours", "0-1 Hour", "0-1 Hour", "More than 3 Hours", "0-1 Hour"],
    "Gaming": ["0-1 Hour", "0-1 Hour", "More than 3 Hours", "More than 3 Hours", "2-3 Hours"],
    "Attendance": ["80%-100%", "80%-100%", "80%-100%", "80%-100%", "80%-100%"],
    "Job": ["No", "No", "No", "No", "No"],
    "English": [3, 3, 4, 5, 3],
    "Extra": ["Yes", "Yes", "Yes", "Yes", "Yes"],
    "Semester": ["6th", "7th", "3rd", "4th", "4th"],
    "Last": [3.22, 3.467, 4, 3.8, 3.94],
    "Overall": [3.35, 3.467, 3.72, 3.75, 3.94],
}
ba2 = pd.DataFrame(ba_cols)
ba2.equals(ba)
```

- `equals()` gives `True` when both data frames hold the same values: the two ways build the same table. Every list needs the same number of values.

**Task 4.3: Combine two data frames.**

- Run `all_students = pd.concat([students, ba], ignore_index=True)`, `all_students.shape` and `all_students["Department"].nunique()`.
- `concat()` stacks rows as `rbind()` did. `ignore_index=True` numbers the rows again. If the column names differ, pandas does not stop with an error: it adds columns full of NaN, so check that the number of columns is still 16.

**Task 4.4: Create a column with np.where().**

```
all_students["high_result"] = np.where(all_students["Overall"] >= 3.5, "Yes", "No")
all_students["high_result"].unique()
(all_students["high_result"] == "Yes").sum()
```

- `np.where()` takes a condition, the value if True and the value if False, for every row, as `ifelse()` did.

**Task 4.5: Create a numeric column.**

- Run `all_students["works"] = np.where(all_students["Job"] == "Yes", 1, 0)` and `all_students["works"].sum()`.
- The sum is the number of students with a job.

### Part 5: Types and arrays

This part repeats Part 2 of the week 1 lab. NumPy arrays take the place of R vectors.

**Task 5.1: Check types and create an array.**

- Run `type(7)`, `type(7.0)`, `type("movie")` and `type(True)`. Then run `ratings = np.array([7.4, 8.1, 7.9, 6.8, 7.2])`, `ratings.dtype`, `len(ratings)` and `ratings.sum()`.
- `type()` gives the type of a value. An array holds values of one type, and `dtype` is that type.

**Task 5.2: Mix types in an array.**

- Run `np.array([1, "two", True])` and compare it with the week 1 result.
- An array holds one type, so every value is converted to text, as R converted a mixed vector to character.

**Task 5.3: Add up logical values.**

- Run `watched = np.array([True, True, False, True, False])` and `watched.sum()`.
- True counts as 1 and False as 0, so `sum()` counts the True values.

### Part 6: Categories

This part repeats Tasks 4.3 and 4.4 of the week 1 lab on `students` from Part 3.

**Task 6.1: Order a categorical column.**

```
order = ["Below 40%", "40%-59%", "60%-79%", "80%-100%"]
students["Attendance"] = pd.Categorical(students["Attendance"], categories=order, ordered=True)
students["Attendance"].cat.categories
```

- A categorical column holds a fixed set of values, as a factor did. `categories` sets the order. A value not in `categories` becomes NaN.

**Task 6.2: Turn more columns into categories.**

- Run `students["Gender"] = students["Gender"].astype("category")` and `students["Hometown"] = students["Hometown"].astype("category")`, then `.cat.categories` on each.
- Without a list, the categories are the unique values in alphabetical order, which suits categories with no natural order.

### Part 7: Mean, median and missing values

This part repeats Tasks 5.1 and 5.2 of the week 1 lab.

**Task 7.1: Find the mean and the median.**

- Run `students["Overall"].mean()` and `students["Overall"].median()`.
- The mean is the sum divided by the count; the median is the middle sorted value.

**Task 7.2: Calculate with a missing value.**

- Run `marks = pd.Series([3.2, np.nan, 3.8, 4])`, then `marks.mean()`, `marks.mean(skipna=False)` and `marks.isna()`.
- `np.nan` marks a missing value and shows as NaN. pandas skips missing values by default; R did not. `skipna=False` gives the R result.

### Part 8: Missing values and KeyError

This part repeats Tasks 5.3 and 5.4 of the week 1 lab.

**Task 8.1: Count missing values in the data.**

- Run `students["Overall"].isna().sum()` and `students.isna().sum().sum()`.
- Both are 0, so this data has no missing values.

**Task 8.2: Read a KeyError.**

- Run `students["Height"]` and read the error.
- A column that does not exist raises a `KeyError`; R returned NULL. A missing value is different: it takes a place in the column.

### Homework: pandas practice on the green taxi data

Answer ten questions about the NYC green taxi trips of July 2026.

First add `pyarrow`, the library pandas uses to read parquet files. In the terminal, run:

```
uv add pyarrow
```

`uv` installs the library and records it in `pyproject.toml` and `uv.lock`. Open both files and find the new lines. If a notebook is already open, restart its kernel.

Then create a notebook, `lab2_homework.ipynb`, in `submissions/`. Run this in the first cell:

```
import numpy as np
import pandas as pd

url = "https://d37ci6vzurychx.cloudfront.net/trip-data/green_tripdata_2026-07.parquet"
df = pd.read_parquet(url)
```

`read_parquet()` reads a parquet file the way `read_csv()` reads a CSV file. Week 3 explains parquet. Answer each question in its own cell, start the cell with a comment such as `# Q1` and print the answer.

1. How many rows and columns does `df` have?
2. What is the type of each column, and how many missing values does each column hold?
3. List the distinct values of `payment_type` with the number of trips for each. Then convert the column to a category type and print its categories.
4. What are the mean and the median of `trip_distance`? Which is larger, and what does that suggest?
5. Show the row at position 10. Then show `fare_amount`, `tip_amount` and `total_amount` for the first three rows.
6. How many trips are longer than 10 miles?
7. How many trips were paid by credit card (`payment_type` 1) and carried two or more passengers?
8. Add a column `fare_per_mile` (`fare_amount` divided by `trip_distance`) for the trips with a distance above 0. What is its mean?
9. Add a column `long_trip` that is `"Yes"` when `trip_distance` is 5 miles or more and `"No"` otherwise. How many trips are `"Yes"`?
10. Find the mean of `passenger_count`, then the mean with missing values included (`skipna=False`). If they differ, explain why in a markdown cell.

Run Restart and Run All, then save the notebook in `submissions/` before the week 3 lab.

## Common errors

For errors not listed, ask the lecturer or debug responsibly with AI.

| Task | Error or symptom | Resolution |
| --- | --- | --- |
| Before the lab | The codespace takes a long time to start | Wait for the Explorer to appear; do not refresh |
| 1.1 | The notebook asks for a kernel | Choose **Select Kernel**, then the `.venv` environment |
| Any | `NameError: name 'pd' is not defined` | Run the import cell first, or Restart and Run All |
| 2.1 | `FileNotFoundError: data/movies.csv` | Check the name in the Explorer; the `data` folder is inside `w2`, and the notebook runs from `w2` |
| 2.3 | `KeyError: 'Rating'` | Column names are case sensitive; use `rating` |
| 2.4 | The wrong row or value comes back | pandas counts from 0: R's `[3, 5]` is `iloc[2, 4]` |
| 3.1 | `HTTPError` or a parsing error from the web address | Copy the whole address again, including `&export=download` |
| 3.2 | `FileNotFoundError: data/student_metrics.csv` | The file is in the `data` folder inside `w2`; check the name |
| 4.1 | `SyntaxError` in the condition | Use `==`, not `=` |
| 4.1 | `KeyError: 'Department'` | Put the column name in quotes and inside `students[...]` |
| 4.2 | `ValueError: All arrays must be of the same length` | A list in `ba_cols` holds more or fewer than five values; copy the cell again |
| 4.2 | `False` from the column comparison | A key is misspelled; compare `ba.columns` with `students.columns` |
| 4.3 | More than 16 columns after `concat` | The column names differ; compare `students.columns` with `ba.columns` |
| 6.1 | Every value becomes NaN after `pd.Categorical` | A category is misspelled; compare with `students["Attendance"].unique()` |
| 8.2 | `KeyError: 'Height'` | Expected: the column does not exist. Check a column name with `students.columns` |
| Homework | `ImportError` mentioning `pyarrow` | Run `uv add pyarrow` in the terminal, then restart the kernel |
| Homework | `HTTPError` or a timeout reading the parquet address | Check the connection and copy the address again without extra spaces; the file is read from the web |
| Homework Q7 | `0` trips, or a `TypeError` after converting `payment_type` in Q3 | Compare with the number `1`, not the text `"1"` |

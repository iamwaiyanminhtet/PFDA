# Week 1 — Lab Brief 1: Introduction to R

## Preface

R is a programming language built for statistics and data analysis. In this lab you write short R programs in Posit Cloud, a website that runs R in your browser, so there is nothing to install.

## Learning outcomes

- Write basic R scripts for common data analysis tasks
- Understand the significance of vectors and data frames in data analysis
- Read data from CSV files and from a web address into a data frame, and build a small one by hand
- Transform data: handle missing values, select rows, combine data frames and create new columns

## Before the lab

- Create your Posit Cloud account here: https://login.posit.cloud/register?redirect=https%3A%2F%2Fclient.login.posit.cloud%2Foauth%2Flogin%3Fshow_auth%3D0%26show_login%3D0 (use the email address your invitation was sent to). The same link is on the week 1 Moodle page.
- Confirm your address from the verification email. Check your spam folder if it has not arrived after a few minutes.
- Log in and open the course project. Wait for it to finish loading; do not refresh the page.
- Optional: read section 1.6 of the module textbook and watch the two short R videos on Moodle (syntax, data structures).

### Navigating Posit Cloud

- **Script editor** (top left): where you type and keep your code.
- **Console** (bottom left): where results and error messages appear.
- **Environment** (top right): the objects you have created.
- **Files and Plots** (bottom right): your project files and any chart you draw.

Press Ctrl+Enter (Cmd+Enter on a Mac) to run the line your cursor is on. Select several lines first to run them together.

### R syntax

A **function** is an action: its name, then brackets holding its inputs. An **argument** is one of those inputs. Store a result under a name with the arrow `<-`: put the value on the right into the name on the left.

| Pattern | Meaning | Example |
| --- | --- | --- |
| `name <- value` | Store a value under a name | `ratings <- c(7.4, 8.1)` |
| `function(...)` | Run an action; inputs go inside the brackets | `sum(ratings)` |
| `c(...)` | Combine values into a vector | `c(1, 2, 3)` |
| `name = value` inside brackets | A named argument | `header = TRUE` |
| `"text"` | Text goes in quotes; numbers and TRUE or FALSE do not | `"movies.csv"` |
| `table$column` | Pick one column from a data frame | `movies$rating` |
| `table[rows, columns]` | Rows before the comma, columns after; leave a part empty to keep all | `movies[3, ]` |
| `==` | Test whether two values are equal; `=` is not a test | `Job == "Yes"` |
| `# note` | A comment; R ignores the rest of the line | `# my first note` |

R is case sensitive: `movies` and `Movies` are different names. Every opening bracket or quote needs a closing one.

## Instructions

The code is in three scripts in the Files panel: `0_vectors.r` (Part 2), `1_dataframes.r` (Parts 3 and 4) and `2_transform.r` (Parts 5 and 6). Run the lines one at a time and read the Console before moving on. The data files are in the `data` folder in the same panel. The lab debrief with solutions is released at the end of the week, so try every task first.

### Part 1: Setup

**Task 1.1: Open the project.**

- Log in to Posit Cloud, open the course workspace and the project for T1 session A. Wait until all four panels appear.

**Task 1.2: Open a script and run a line.**

- Click `0_vectors.r` in the Files panel. Click the first line and press Ctrl+Enter.
- The line runs in the Console, which shows the result or an error. `print()` shows whatever is inside its brackets.

### Part 2: Data types and vectors

Every value in R has a type. A vector is an ordered list of values of one type, and every data set is built from vectors.

**Task 2.1: Check the type of a value.**

- Run `class(7)`, `class(7L)`, `class("movie")` and `class(TRUE)`.
- numeric is any number; integer is a whole number written with an L; character is text in quotes; logical is TRUE or FALSE, in capitals without quotes.

**Task 2.2: Create a vector.**

- Run `ratings <- c(7.4, 8.1, 7.9, 6.8, 7.2)`, then `ratings`, `class(ratings)` and `length(ratings)`.
- `c()` combines values into a vector, whose type is the type of its values. `length()` counts the values.

**Task 2.3: Mix types in a vector.**

- Run `c(1, "two", TRUE)`.
- A vector holds one type, so R converts every value to the most general type, here character. That is why every value shows in quotes.

**Task 2.4: Add up the values.**

- Run `sum(ratings)`. Then run `minutes <- c(112, 98, 134, 105, 126)` and `sum(minutes)`.

**Task 2.5: Add up logical values.**

- Run `watched <- c(TRUE, TRUE, FALSE, TRUE, FALSE)` and `sum(watched)`.
- TRUE counts as 1 and FALSE as 0, so `sum()` counts the TRUE values. `ratings`, `minutes` and `watched` are columns of the movie table in Part 3.

### Part 3: CSV files and data frames

A CSV file is plain text with one row per line and values separated by commas. `movies.csv` holds five movies:

```
title,year,genre,minutes,rating,watched
Midnight Harbour,2019,Drama,112,7.4,TRUE
Cloud Runners,2021,Animation,98,8.1,TRUE
The Last Signal,2016,Sci-Fi,134,7.9,FALSE
Paper Lanterns,2022,Romance,105,6.8,TRUE
Iron Valley,2018,Action,126,7.2,FALSE
```

**Task 3.1: Look at the file.**

- Open the `data` folder in the Files panel, click `movies.csv`, choose **View File** and compare it with the listing.
- The first line holds the column names (the header). Each other line is one movie.

**Task 3.2: Read the file with read.table().**

- Run `movies <- read.table("data/movies.csv", header = TRUE, sep = ",")`, then `movies`. Then run `read.table("data/movies.csv", sep = ",")` and look at the first row.
- `header = TRUE` says the first line holds column names; `sep = ","` says commas separate values. Without the header setting, the column names are read as a movie.

**Task 3.3: Read the file with read.csv().**

- Run `movies <- read.csv("data/movies.csv")` and display `movies`.
- `read.csv()` is `read.table()` with `header = TRUE` and `sep = ","` already set.

**Task 3.4: Describe the data frame.**

- Run `class(movies)`, `dim(movies)` and `str(movies)`.
- A data frame is a table: each row is one observation (a movie), each column one variable. `dim()` gives rows, then columns. `str()` lists each column with its type.

**Task 3.5: Pick out a column with the dollar sign.**

- Run `movies$rating`, `movies$title` and `sum(movies$minutes)`.
- The result is a vector, so everything from Part 2 works on it.

**Task 3.6: Pick out values with square brackets.**

- Run `movies[3, 5]`, `movies[3, ]`, `movies[, "genre"]` and `movies[1:2, c("title", "rating")]`.
- `[rows, columns]`: a number picks by position, a quoted name picks a column, an empty space keeps everything. `1:2` means 1 to 2. Do not leave out the comma.

**Task 3.7: Add a column.**

- Run `movies$hours <- movies$minutes / 60`, then display `movies`.
- Assigning to a new column name creates the column; the calculation runs on every row.

**Task 3.8: Save the data frame to a CSV file.**

- Run `write.csv(movies, "movies_hours.csv", row.names = FALSE)` and open the new file with **View File**.
- `row.names = FALSE` leaves out the row-number column R would otherwise add.

### Part 4: Data from a web address

This part reads two tables. The first is a products table of 100 rows held at a web address, with columns such as Name, Brand, Category, Price and Stock. The second, `data/student_metrics.csv`, holds one row per student, with columns such as Department, Gender, Attendance, Job and Overall (overall result, up to 4).

**Task 4.1: Read data from a web address.**

- Run `url <- "https://drive.google.com/uc?id=107Sqmt1sk6oGcKL_TwNVqz5wMJBavsoq&export=download"` and `products <- read.csv(url)`. Then run `head(products)`, `dim(products)` and `str(products)`.
- `read.csv()` accepts a web address in place of a file name. `head()` shows the first six rows.

**Task 4.2: Read the student data and list the distinct values of a column.**

- Run `students <- read.csv("data/student_metrics.csv")`, then `head(students)`, `dim(students)` and `str(students)`.
- Run `unique(students$Department)`, `unique(students$Hometown)` and `length(unique(students$Department))`.
- `unique()` returns each value once; `length()` counts them.

**Task 4.3: Turn a column into a factor.**

- Run `levels(factor(students$Attendance))`. Then run:

```
students$Attendance <- factor(students$Attendance, levels = c("Below 40%", "40%-59%", "60%-79%", "80%-100%"))
levels(students$Attendance)
class(students$Attendance)
```

- A factor holds categories; its levels are the allowed values. Levels sort alphabetically unless `levels =` is given, which is why "Below 40%" came last. A value not in `levels` becomes NA.

**Task 4.4: Turn more columns into factors.**

- Run `students$Gender <- factor(students$Gender)` and `students$Hometown <- factor(students$Hometown)`, then `levels()` on each.
- Without `levels =`, levels are the unique values in alphabetical order, which suits categories with no natural order.

### Part 5: Statistics and missing values

Parts 5 and 6 are in `2_transform.r`. Its first two lines read the data again, so the script runs on its own.

**Task 5.1: Find the mean and the median.**

- Run `mean(students$Overall)` and `median(students$Overall)`.
- The mean is the sum divided by the count; the median is the middle sorted value. When they differ, the data is not evenly spread around its mean.

**Task 5.2: Calculate with a missing value.**

- Run `marks <- c(3.2, NA, 3.8, 4)`, then `mean(marks)`, `mean(marks, na.rm = TRUE)` and `is.na(marks)`.
- NA marks a missing value and makes the result NA. `na.rm = TRUE` removes missing values first.

**Task 5.3: Compare NA and NULL.**

- Run `length(c(3.2, NA, 3.8))`, `length(c(3.2, NULL, 3.8))` and `students$Height`.
- NA takes a place in a vector; NULL means nothing and disappears. A column that does not exist returns NULL.

**Task 5.4: Count missing values in the data.**

- Run `sum(is.na(students$Overall))` and `sum(is.na(students))`.
- Both are 0, so this data has no missing values.

### Part 6: Selecting, combining and creating data

**Task 6.1: Select rows and columns with subset().**

```
cse <- subset(students, Department == "Computer Science and Engineering")
dim(cse)
top <- subset(students, Overall >= 3.5, select = c(Department, Overall))
dim(top)
```

- `subset()` keeps the rows where the condition is TRUE; `select =` keeps the named columns. Inside `subset()`, column names need no dollar sign or quotes.

**Task 6.2: Build a second data frame by hand.**

- Copy the block below into the script and run it. Then run `dim(ba)` and `unique(ba$Department)`, and compare `names(students)` and `names(ba)`.

```
ba <- data.frame(
  Department  = c("Business Administration", "Business Administration", "Business Administration", "Business Administration", "Business Administration"),
  Gender      = c("Male", "Female", "Male", "Male", "Female"),
  HSC         = c(4.17, 4.92, 5, 4, 2.19),
  SSC         = c(4.84, 5, 4.83, 4.5, 3.17),
  Income      = c("Low (Below 15,000)", "Upper middle (30,000-50,000)", "Lower middle (15,000-30,000)", "High (Above 50,000)", "Lower middle (15,000-30,000)"),
  Hometown    = c("Village", "City", "Village", "City", "Village"),
  Computer    = c(3, 3, 3, 5, 3),
  Preparation = c("More than 3 Hours", "0-1 Hour", "0-1 Hour", "More than 3 Hours", "0-1 Hour"),
  Gaming      = c("0-1 Hour", "0-1 Hour", "More than 3 Hours", "More than 3 Hours", "2-3 Hours"),
  Attendance  = c("80%-100%", "80%-100%", "80%-100%", "80%-100%", "80%-100%"),
  Job         = c("No", "No", "No", "No", "No"),
  English     = c(3, 3, 4, 5, 3),
  Extra       = c("Yes", "Yes", "Yes", "Yes", "Yes"),
  Semester    = c("6th", "7th", "3rd", "4th", "4th"),
  Last        = c(3.22, 3.467, 4, 3.8, 3.94),
  Overall     = c(3.35, 3.467, 3.72, 3.75, 3.94)
)
```

- `data.frame()` builds a table from named columns. Each column is a vector made with `c()`, and every vector needs the same number of values, here five: row 1 is the first value of every column. These are five Business Administration students. The columns match those of the first data frame.

**Task 6.3: Combine two data frames with rbind().**

- Run `all_students <- rbind(students, ba)`, `dim(all_students)` and `length(unique(all_students$Department))`.
- `rbind()` stacks rows; column names must match. Joining data from different sources is called data integration.

**Task 6.4: Create a column with ifelse().**

```
all_students$high_result <- ifelse(all_students$Overall >= 3.5, "Yes", "No")
unique(all_students$high_result)
sum(all_students$high_result == "Yes")
```

- `ifelse()` takes a condition, the value if TRUE and the value if FALSE, for every row. Creating columns from existing ones is called feature engineering.

**Task 6.5: Create a numeric column.**

- Run `all_students$works <- ifelse(all_students$Job == "Yes", 1, 0)` and `sum(all_students$works)`.
- The sum is the number of students with a job.

## Common errors

For errors not listed, ask the lecturer or debug responsibly with AI.

| Task | Error or symptom | Resolution |
| --- | --- | --- |
| Before the lab | No verification email | Check spam, then request it again |
| 1.1 | Project is slow to open | Wait for the four panels; do not refresh. Ask the lecturer if nothing loads after five minutes |
| 1.2 | Nothing happens on Ctrl+Enter | Click inside the script first |
| Any | `object 'Movies' not found` | R is case sensitive: `movies` |
| Any | Console shows `+` and waits | A bracket or quote is open. Press Esc and run the line again |
| Any | `unexpected symbol` | A comma, operator or quote is missing |
| 3.2, 3.3, 4.2 | `cannot open file` and a file name | Check that the file is in the `data` folder in the Files panel and that the path in quotes starts with `data/` |
| 3.2 | Columns named V1, V2; names in the first row | `header = TRUE` is missing |
| 3.5 | `movies$Rating` returns NULL | Use `rating`, in lower case |
| 3.6 | `undefined columns selected` | The comma is missing, or a column name is misspelled |
| 4.1 | `cannot open URL` or 404 | Copy the address again without extra spaces |
| 4.3 | Every value becomes NA after `factor()` | A level is misspelled; compare with `unique()` |
| 5.2 | `mean(marks)` returns NA | Add `na.rm = TRUE` |
| 6.1 | `unused argument` | Use `==`, not `=`, in the condition |
| 6.2 | `arguments imply differing number of rows` | A `c()` holds more or fewer than five values; copy the block again |
| 6.3 | `names do not match previous names` | Compare the column names with `names()` |

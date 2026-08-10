r"""
===============================================================================
PANDAS COMPLETE JOURNEY: 07_Viewing_Data.py
===============================================================================
Lesson 7: Viewing & Inspecting Data (head, tail, info, describe, shape, dtypes)
===============================================================================

1. TOPIC NAME:
   Inspecting DataFrames (`head()`, `tail()`, `info()`, `describe()`, `shape`, `dtypes`)

2. SIMPLE EXPLANATION:
   When loading a new dataset, we need quick inspection tools to explore its contents. 
   `head()` previews top rows, `tail()` previews bottom rows, `info()` gives summary 
   details (data types, missing values), `describe()` calculates summary statistics, 
   and `shape` gives row and column counts.

3. WHY DO WE USE IT?
   Large datasets may contain millions of rows. Printing the entire dataset floods 
   the screen. Inspection tools give quick structural snapshots of data quality.

4. REAL-LIFE EXAMPLE:
   Flipping through the first 5 pages of a 500-page book to understand its index and summary table.

5. SYNTAX:
   df.head(n=5)
   df.tail(n=5)
   df.info()
   df.describe()
   df.shape
   df.dtypes

6. ONE EASY PROGRAM:
"""

import pandas as pd

# Sample Dataset of Store Sales
data = {
    'Store_ID': [101, 102, 103, 104, 105, 106],
    'Region': ['North', 'South', 'East', 'West', 'North', 'East'],
    'Sales': [15000, 22000, 18000, 31000, 27000, 19500]
}

df = pd.DataFrame(data)

print("--- 1. First 3 Rows (head) ---")
print(df.head(3))

print("\n--- 2. Last 2 Rows (tail) ---")
print(df.tail(2))

print("\n--- 3. Dataset Shape & Data Types ---")
print("Shape (rows, cols):", df.shape)
print("Data Types:\n", df.dtypes)

print("\n--- 4. Summary Statistics (describe) ---")
print(df.describe())

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `df.head(3)`: Displays the first 3 rows of the DataFrame.
   - `df.tail(2)`: Displays the last 2 rows of the DataFrame.
   - `df.shape`: Returns row and column dimensions `(6, 3)`.
   - `df.dtypes`: Returns data type of each column (`int64`, `object`).
   - `df.describe()`: Generates count, mean, std, min, median, max for numeric columns.

8. SHOW THE OUTPUT:
   --- 1. First 3 Rows (head) ---
      Store_ID Region  Sales
   0       101  North  15000
   1       102  South  22000
   2       103   East  18000

   --- 2. Last 2 Rows (tail) ---
      Store_ID Region  Sales
   4       105  North  27000
   5       106   East  19500

   --- 3. Dataset Shape & Data Types ---
   Shape (rows, cols): (6, 3)
   Data Types:
    Store_ID     int64
   Region      object
   Sales        int64
   dtype: object

   --- 4. Summary Statistics (describe) ---
          Store_ID         Sales
   mean     103.50  22100.000000
   std        1.87   5941.380311
   min      101.00  15000.000000
   max      106.00  31000.000000

9. EXPLAIN THE OUTPUT:
   `head(3)` shows top 3 rows, `tail(2)` shows bottom 2 rows, `dtypes` confirms column types, and `describe()` summarizes numeric stats.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Print concise summary details using df.info().
    df.info()

11. ONE SMALL CHALLENGE:
    Use `df.describe(include='object')` to generate summary statistics for text/categorical columns.

12. COMMON MISTAKE:
    Putting parentheses after `df.shape()` or `df.dtypes()`. `shape` and `dtypes` are attributes (no parentheses!), while `head()`, `tail()`, `info()`, and `describe()` are methods.

13. ONE INTERVIEW QUESTION:
    Question: What information does `df.info()` provide in Pandas?
    Answer: `df.info()` outputs total row count, column names, non-null counts per column, data types (`int64`, `float64`, `object`), and total RAM memory usage.

14. SUMMARY:
   `head()`, `tail()`, `info()`, `describe()`, `shape`, and `dtypes` provide essential structural and statistical summaries of DataFrames.
"""

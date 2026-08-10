r"""
===============================================================================
PANDAS COMPLETE JOURNEY: 15_Duplicate_Data.py
===============================================================================
Lesson 15: Handling Duplicate Data (duplicated, drop_duplicates)
===============================================================================

1. TOPIC NAME:
   Identifying & Removing Duplicates (`duplicated()`, `drop_duplicates()`)

2. SIMPLE EXPLANATION:
   Duplicate data occurs when two or more rows in a DataFrame contain identical values. 
   Pandas provides `df.duplicated()` to flag duplicate rows and `df.drop_duplicates()` 
   to delete repeated rows, keeping only unique records.

3. WHY DO WE USE IT?
   Duplicate records distort statistical analyses, inflate revenue metrics, and 
   cause data leakage during machine learning model training.

4. REAL-LIFE EXAMPLE:
   A customer accidentally submitting an online order form twice, creating two identical invoice records.

5. SYNTAX:
   df.duplicated(subset=['Col'])
   df.drop_duplicates(subset=['Col'], keep='first')

6. ONE EASY PROGRAM:
"""

import pandas as pd

# Dataset with repeated rows
data = {
    'Customer_ID': [101, 102, 101, 103, 102],
    'Name': ['Alice', 'Bob', 'Alice', 'Charlie', 'Bob'],
    'Spend': [150, 200, 150, 300, 200]
}
df = pd.DataFrame(data)

print("Original DataFrame with Duplicates:\n", df)

# 1. Identify duplicate rows
print("\n1. Duplicate Rows Flag (True = Duplicate):\n", df.duplicated())

# 2. Count total duplicate rows
print("Total Duplicate Rows:", df.duplicated().sum())

# 3. Drop duplicate rows (Keep first occurrence)
df_unique = df.drop_duplicates()
print("\n2. DataFrame After Dropping Duplicates:\n", df_unique)

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `df.duplicated()`: Scans rows top-to-bottom and marks 2nd occurrence of repeated rows as `True`.
   - `df.duplicated().sum()`: Counts total `True` values (2 duplicates found).
   - `df.drop_duplicates()`: Deletes identical duplicate rows, leaving 3 unique customer records.

8. SHOW THE OUTPUT:
   Original DataFrame with Duplicates:
      Customer_ID     Name  Spend
   0          101    Alice    150
   1          102      Bob    200
   2          101    Alice    150
   3          103  Charlie    300
   4          102      Bob    200

   1. Duplicate Rows Flag (True = Duplicate):
   0    False
   1    False
   2     True
   3    False
   4     True
   dtype: bool
   Total Duplicate Rows: 2

   2. DataFrame After Dropping Duplicates:
      Customer_ID     Name  Spend
   0          101    Alice    150
   1          102      Bob    200
   3          103  Charlie    300

9. EXPLAIN THE OUTPUT:
   Rows index 2 (Alice) and index 4 (Bob) were detected as duplicates and removed, leaving rows 0, 1, and 3.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Drop duplicates based on 'Customer_ID' column only.
    df_unique_cust = df.drop_duplicates(subset=['Customer_ID'])
    print("Unique Customers:\n", df_unique_cust)

11. ONE SMALL CHALLENGE:
    Use `df.drop_duplicates(keep='last')` to keep the LAST occurrence of duplicate rows instead of the first.

12. COMMON MISTAKE:
    Forgetting that `drop_duplicates()` compares ALL columns by default. If rows differ in even one column, they won't be treated as duplicates unless `subset=['Col']` is specified.

13. ONE INTERVIEW QUESTION:
    Question: What does `keep='last'` do in `df.drop_duplicates()`?
    Answer: It keeps the last occurring duplicate row in the DataFrame and deletes all earlier occurrences.

14. SUMMARY:
   `duplicated()` flags repeated rows and `drop_duplicates()` purges duplicate records to ensure data integrity.
"""

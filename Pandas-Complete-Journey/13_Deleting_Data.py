r"""
===============================================================================
PANDAS COMPLETE JOURNEY: 13_Deleting_Data.py
===============================================================================
Lesson 13: Deleting Rows & Columns with .drop()
===============================================================================

1. TOPIC NAME:
   Deleting Data (`.drop()`, `axis=0`, `axis=1`)

2. SIMPLE EXPLANATION:
   Deleting means removing unwanted rows or columns from a DataFrame. 
   We use `df.drop()`. 
   To delete **columns**, we set `axis=1` (or specify `columns=['col1']`). 
   To delete **rows**, we set `axis=0` (or specify `index=[row_indices]`).

3. WHY DO WE USE IT?
   Raw datasets often contain unnecessary columns (like User_SSN, Temp_ID) or 
   corrupted rows that should be removed before modeling.

4. REAL-LIFE EXAMPLE:
   Trimming unnecessary fields from a customer registration table before saving.

5. SYNTAX:
   df.drop(columns=['col1', 'col2'])
   df.drop(index=[row_idx1, row_idx2])
   df.drop(labels, axis=1)

6. ONE EASY PROGRAM:
"""

import pandas as pd

# Employee Dataset
data = {
    'Emp_ID': [1, 2, 3, 4],
    'Name': ['Alice', 'Bob', 'Charlie', 'David'],
    'Temp_Notes': ['Pass', 'Fail', 'Pass', 'Pass'],
    'Salary': [50000, 60000, 75000, 80000]
}
df = pd.DataFrame(data)

print("Original DataFrame:\n", df)

# 1. Drop single column ('Temp_Notes') using columns parameter
df_no_notes = df.drop(columns=['Temp_Notes'])
print("\n1. After Dropping Column 'Temp_Notes':\n", df_no_notes)

# 2. Drop row by index position (Row index 1: Bob)
df_no_row1 = df_no_notes.drop(index=[1])
print("\n2. After Dropping Row Index 1:\n", df_no_row1)

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `df.drop(columns=['Temp_Notes'])`: Removes the column `'Temp_Notes'` (`axis=1`).
   - `df_no_notes.drop(index=[1])`: Removes row at index 1 (`axis=0`).

8. SHOW THE OUTPUT:
   Original DataFrame:
      Emp_ID     Name Temp_Notes  Salary
   0       1    Alice       Pass   50000
   1       2      Bob       Fail   60000
   2       3  Charlie       Pass   75000
   3       4    David       Pass   80000

   1. After Dropping Column 'Temp_Notes':
      Emp_ID     Name  Salary
   0       1    Alice   50000
   1       2      Bob   60000
   2       3  Charlie   75000
   3       4    David   80000

   2. After Dropping Row Index 1:
      Emp_ID     Name  Salary
   0       1    Alice   50000
   2       3  Charlie   75000
   3       4    David   80000

9. EXPLAIN THE OUTPUT:
   Column `'Temp_Notes'` was dropped, and row index 1 (`Bob`) was removed cleanly.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Drop multiple columns ['Emp_ID', 'Temp_Notes'].
    df_slim = df.drop(columns=['Emp_ID', 'Temp_Notes'])
    print("Slimmed DataFrame:\n", df_slim)

11. ONE SMALL CHALLENGE:
    Drop the last row of a DataFrame using `df.drop(index=df.index[-1])`.

12. COMMON MISTAKE:
    Forgetting `axis=1` when dropping columns by string name `df.drop('Col_Name')` (causes `KeyError: 'Col_Name' not found in axis`). Always use `columns=['Col_Name']` or `axis=1`.

13. ONE INTERVIEW QUESTION:
    Question: How do you permanently modify a DataFrame when dropping columns without returning a new copy?
    Answer: By using `inplace=True`, for example `df.drop(columns=['Unwanted'], inplace=True)`.

14. SUMMARY:
   `df.drop()` deletes specified rows or columns from a DataFrame.
"""

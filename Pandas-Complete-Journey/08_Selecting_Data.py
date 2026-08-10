r"""
===============================================================================
PANDAS COMPLETE JOURNEY: 08_Selecting_Data.py
===============================================================================
Lesson 8: Selecting Data (Columns, loc Label Indexing vs iloc Positional Indexing)
===============================================================================

1. TOPIC NAME:
   Selecting Data (`df['col']`, `.loc[]`, `.iloc[]`)

2. SIMPLE EXPLANATION:
   To extract specific columns or rows from a DataFrame, we use three selection tools:
   - `df['Column']`: Selects a single column (returns a Series).
   - `df.loc[row_label, col_label]`: Selects data using string **labels**.
   - `df.iloc[row_index, col_index]`: Selects data using integer **positions** (0-based).

3. WHY DO WE USE IT?
   Data selection allows us to retrieve specific subsets of data, such as selecting 
   the 'Email' column or grabbing rows 10 through 20.

4. REAL-LIFE EXAMPLE:
   - `df['Name']`: Grabbing the Name column from a class registry.
   - `.loc['Row_A', 'Age']`: Looking up Person A by name and reading their Age.
   - `.iloc[0, 1]`: Looking up 1st row, 2nd column by position.

5. SYNTAX:
   df['Column_Name']
   df[['Col1', 'Col2']]
   df.loc[row_label, col_label]
   df.iloc[row_position, col_position]

6. ONE EASY PROGRAM:
"""

import pandas as pd

# Creating a DataFrame with custom row labels
data = {
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Age': [25, 30, 35],
    'Salary': [50000, 60000, 75000]
}
df = pd.DataFrame(data, index=['Emp_A', 'Emp_B', 'Emp_C'])

print("Full DataFrame:\n", df)

# 1. Select single column
print("\n1. Select 'Name' Column:\n", df['Name'])

# 2. Select using .loc (Label-based)
print("\n2. Select using .loc['Emp_B', 'Salary']:", df.loc['Emp_B', 'Salary'])

# 3. Select using .iloc (Integer position-based)
print("3. Select using .iloc[0, 1] (Row 0, Col 1):", df.iloc[0, 1])

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `df['Name']`: Selects column `'Name'` as a Pandas Series.
   - `df.loc['Emp_B', 'Salary']`: Finds row labeled `'Emp_B'` and column labeled `'Salary'`, returning `60000`.
   - `df.iloc[0, 1]`: Finds 1st row (index 0) and 2nd column (index 1), returning Age `25`.

8. SHOW THE OUTPUT:
   Full DataFrame:
           Name  Age  Salary
   Emp_A  Alice   25   50000
   Emp_B    Bob   30   60000
   Emp_C  Charlie 35   75000

   1. Select 'Name' Column:
   Emp_A      Alice
   Emp_B        Bob
   Emp_C    Charlie
   Name: Name, dtype: object

   2. Select using .loc['Emp_B', 'Salary']: 60000
   3. Select using .iloc[0, 1] (Row 0, Col 1): 25

9. EXPLAIN THE OUTPUT:
   `df['Name']` returns a Series, `.loc` accesses data by row/col text names, and `.iloc` accesses data by row/col integer numbers.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Select multiple columns ['Name', 'Salary'].
    subset = df[['Name', 'Salary']]
    print("Subset Columns:\n", subset)

11. ONE SMALL CHALLENGE:
    Use `.iloc` to select the first 2 rows and first 2 columns (`df.iloc[0:2, 0:2]`).

12. COMMON MISTAKE:
    Confusing `.loc` and `.iloc`. `.loc` requires LABELS (e.g., `'Emp_A'`), while `.iloc` requires INTEGER POSITIONS (e.g., `0`).

13. ONE INTERVIEW QUESTION:
    Question: What is the key difference between `.loc` and `.iloc` in Pandas?
    Answer: `.loc` is label-based (uses row and column string/custom index names), whereas `.iloc` is integer position-based (uses zero-based numerical indices).

14. SUMMARY:
   `df['col']` selects columns, `.loc[]` selects data by text labels, and `.iloc[]` selects data by integer positions.
"""

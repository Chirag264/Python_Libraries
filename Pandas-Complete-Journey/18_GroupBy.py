r"""
===============================================================================
PANDAS COMPLETE JOURNEY: 18_GroupBy.py
===============================================================================
Lesson 18: Data Aggregation with GroupBy (.groupby)
===============================================================================

1. TOPIC NAME:
   Data Grouping & Aggregation (`df.groupby()`, `.sum()`, `.mean()`, `.agg()`)

2. SIMPLE EXPLANATION:
   `groupby()` groups rows together based on shared values in a category column 
   (like Department, City, or Category) and calculates summary metrics for each group. 
   It follows a 3-step pattern: **Split** data into groups, **Apply** a function (like `sum` or `mean`), and **Combine** results into a table.

3. WHY DO WE USE IT?
   GroupBy is essential for business reporting: finding total sales per region, 
   average salary per department, or order counts per customer.

4. REAL-LIFE EXAMPLE:
   Sorting a stack of student test papers into separate piles per classroom section, 
   then calculating the average score for each section.

5. SYNTAX:
   df.groupby('Category_Col')['Numeric_Col'].sum()
   df.groupby('Category_Col').agg({'Col1': 'mean', 'Col2': 'sum'})

6. ONE EASY PROGRAM:
"""

import pandas as pd

# Company Sales Dataset
data = {
    'Department': ['Sales', 'Sales', 'IT', 'IT', 'HR'],
    'Employee': ['Alice', 'Bob', 'Charlie', 'David', 'Emma'],
    'Salary': [50000, 60000, 75000, 85000, 55000]
}
df = pd.DataFrame(data)

print("Original Employee Dataset:\n", df)

# 1. Calculate Average Salary per Department
avg_salary = df.groupby('Department')['Salary'].mean()
print("\n1. Average Salary per Department:\n", avg_salary)

# 2. Multiple Aggregations using .agg()
dept_stats = df.groupby('Department')['Salary'].agg(['count', 'min', 'max'])
print("\n2. Department Salary Stats (count, min, max):\n", dept_stats)

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `df.groupby('Department')['Salary'].mean()`: Groups rows by `'Department'`, selects `'Salary'`, and calculates group means (`HR: 55000`, `IT: 80000`, `Sales: 55000`).
   - `.agg(['count', 'min', 'max'])`: Calculates employee count, minimum salary, and maximum salary per department simultaneously.

8. SHOW THE OUTPUT:
   Original Employee Dataset:
     Department Employee  Salary
   0      Sales    Alice   50000
   1      Sales      Bob   60000
   2         IT  Charlie   75000
   3         IT    David   85000
   4         HR     Emma   55000

   1. Average Salary per Department:
   Department
   HR       55000.0
   IT       80000.0
   Sales    55000.0
   Name: Salary, dtype: float64

   2. Department Salary Stats (count, min, max):
               count    min    max
   Department                     
   HR              1  55000  55000
   IT              2  75000  85000
   Sales           2  50000  60000

9. EXPLAIN THE OUTPUT:
   `groupby('Department')` successfully split the 5 employees into 3 department groups and calculated grouped metrics.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Reset index after groupby using .reset_index().
    df_grouped = df.groupby('Department')['Salary'].sum().reset_index()
    print("Grouped with Reset Index:\n", df_grouped)

11. ONE SMALL CHALLENGE:
    Group a sales DataFrame by `'Region'` and calculate total sales using `.sum()`.

12. COMMON MISTAKE:
    Forgetting to select a target numeric column before calling `.mean()`, which causes errors when non-numeric columns are present.

13. ONE INTERVIEW QUESTION:
    Question: What is the Split-Apply-Combine strategy in Pandas?
    Answer: Split-Apply-Combine is the underlying execution workflow of `groupby()`: splitting data into groups based on key values, applying an aggregation function to each group, and combining the results into a data structure.

14. SUMMARY:
   `groupby()` groups rows by categorical keys and evaluates aggregated summary statistics (`mean`, `sum`, `count`, `agg`).
"""

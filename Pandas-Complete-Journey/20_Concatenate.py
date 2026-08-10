r"""
===============================================================================
PANDAS COMPLETE JOURNEY: 20_Concatenate.py
===============================================================================
Lesson 20: Concatenating DataFrames (pd.concat, axis=0, axis=1)
===============================================================================

1. TOPIC NAME:
   Concatenating DataFrames (`pd.concat()`, `axis=0`, `axis=1`, `ignore_index`)

2. SIMPLE EXPLANATION:
   Concatenation means glueing or stacking DataFrames together along an axis. 
   - `axis=0` (default): Stacks DataFrames vertically (top to bottom).
   - `axis=1`: Side-by-side glueing (left to right).
   `ignore_index=True` resets row index numbers smoothly.

3. WHY DO WE USE IT?
   When data is split across multiple files (e.g. `Jan_Sales.csv`, `Feb_Sales.csv`), 
   we concatenate them vertically into one master yearly DataFrame.

4. REAL-LIFE EXAMPLE:
   Stacking two physical stacks of paper reports on top of each other to create a single master file.

5. SYNTAX:
   pd.concat([df1, df2], axis=0, ignore_index=True)
   pd.concat([df1, df2], axis=1)

6. ONE EASY PROGRAM:
"""

import pandas as pd

# Monthly Sales DataFrames
jan_sales = pd.DataFrame({
    'Product': ['Laptop', 'Phone'],
    'Sales': [1000, 500]
})

feb_sales = pd.DataFrame({
    'Product': ['Tablet', 'Monitor'],
    'Sales': [300, 400]
})

print("January Sales:\n", jan_sales)
print("\nFebruary Sales:\n", feb_sales)

# 1. Vertical Concatenation (Stacking top-to-bottom: axis=0)
combined_sales = pd.concat([jan_sales, feb_sales], axis=0, ignore_index=True)
print("\nCombined Master Sales (Vertical Stack):\n", combined_sales)

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `jan_sales` & `feb_sales`: Two DataFrames with identical column structures.
   - `pd.concat([jan_sales, feb_sales], axis=0, ignore_index=True)`: Glues `feb_sales` below `jan_sales` and resets row index from 0 to 3.

8. SHOW THE OUTPUT:
   January Sales:
     Product  Sales
   0  Laptop   1000
   1   Phone    500

   February Sales:
     Product  Sales
   0  Tablet    300
   1 Monitor    400

   Combined Master Sales (Vertical Stack):
      Product  Sales
   0   Laptop   1000
   1    Phone    500
   2   Tablet    300
   3  Monitor    400

9. EXPLAIN THE OUTPUT:
   `pd.concat` combined the 2 rows from January and 2 rows from February into a unified 4-row master table.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Concatenate two DataFrames horizontally (axis=1).
    df_horiz = pd.concat([jan_sales, feb_sales], axis=1)
    print("Horizontal Stack:\n", df_horiz)

11. ONE SMALL CHALLENGE:
    Concatenate three DataFrames `df1`, `df2`, and `df3` vertically into one DataFrame.

12. COMMON MISTAKE:
    Forgetting `ignore_index=True` during vertical concatenation, resulting in duplicate row index numbers (`0, 1, 0, 1`).

13. ONE INTERVIEW QUESTION:
    Question: What is the main difference between `pd.merge()` and `pd.concat()`?
    Answer: `pd.merge()` joins tables horizontally based on matching values in key columns (SQL join), whereas `pd.concat()` glues tables together along rows (`axis=0`) or columns (`axis=1`) based on axis alignment.

14. SUMMARY:
   `pd.concat([df1, df2])` stacks DataFrames vertically (`axis=0`) or side-by-side (`axis=1`).
"""

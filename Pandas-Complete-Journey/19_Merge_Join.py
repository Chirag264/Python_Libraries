r"""
===============================================================================
PANDAS COMPLETE JOURNEY: 19_Merge_Join.py
===============================================================================
Lesson 19: Merging & Joining DataFrames (pd.merge, inner, outer, left, right)
===============================================================================

1. TOPIC NAME:
   Merging & Joining DataFrames (`pd.merge()`, `how='inner'|'left'|'right'|'outer'`)

2. SIMPLE EXPLANATION:
   Merging combines two DataFrames horizontally based on matching values in a key column 
   (similar to SQL JOINs). 
   - `inner`: Keeps only matching key rows in BOTH tables.
   - `left`: Keeps ALL rows from left table, matching rows from right.
   - `outer`: Keeps ALL rows from BOTH tables.

3. WHY DO WE USE IT?
   Real-world databases normalize data into separate tables (e.g. Customers table and Orders table). 
   Merging allows us to connect customer details to order histories using Customer_ID.

4. REAL-LIFE EXAMPLE:
   Matching student roll numbers from an Attendance sheet with a Marks sheet to create a master report.

5. SYNTAX:
   pd.merge(df1, df2, on='Key_Col', how='inner')

6. ONE EASY PROGRAM:
"""

import pandas as pd

# Customers Table
customers = pd.DataFrame({
    'Cust_ID': [1, 2, 3],
    'Name': ['Alice', 'Bob', 'Charlie']
})

# Orders Table
orders = pd.DataFrame({
    'Cust_ID': [1, 2, 4],
    'Product': ['Laptop', 'Phone', 'Tablet']
})

print("Customers Table:\n", customers)
print("\nOrders Table:\n", orders)

# 1. Inner Join: Keeps matching Cust_IDs (1 and 2)
df_inner = pd.merge(customers, orders, on='Cust_ID', how='inner')
print("\n1. Inner Join (Matching IDs only):\n", df_inner)

# 2. Left Join: Keeps ALL customers, matches orders
df_left = pd.merge(customers, orders, on='Cust_ID', how='left')
print("\n2. Left Join (All Customers):\n", df_left)

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `customers` & `orders`: Two separate DataFrames linked by key column `'Cust_ID'`.
   - `pd.merge(customers, orders, on='Cust_ID', how='inner')`: Merges tables keeping only matching `Cust_ID` values `1` and `2`.
   - `how='left'`: Preserves all customer rows (`Alice`, `Bob`, `Charlie`). `Charlie` gets `NaN` for `Product` because he has no order.

8. SHOW THE OUTPUT:
   Customers Table:
      Cust_ID     Name
   0        1    Alice
   1        2      Bob
   2        3  Charlie

   Orders Table:
      Cust_ID Product
   0        1  Laptop
   1        2   Phone
   2        4  Tablet

   1. Inner Join (Matching IDs only):
      Cust_ID   Name Product
   0        1  Alice  Laptop
   1        2    Bob   Phone

   2. Left Join (All Customers):
      Cust_ID     Name Product
   0        1    Alice  Laptop
   1        2      Bob   Phone
   2        3  Charlie     NaN

9. EXPLAIN THE OUTPUT:
   Inner join combined matching IDs 1 and 2. Left join preserved all 3 customers, assigning `NaN` to Charlie's product.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Outer Join to keep all records from both tables.
    df_outer = pd.merge(customers, orders, on='Cust_ID', how='outer')
    print("Outer Join:\n", df_outer)

11. ONE SMALL CHALLENGE:
    Merge two DataFrames where the key column names differ using `left_on='User_ID'` and `right_on='Cust_ID'`.

12. COMMON MISTAKE:
    Merging on key columns with different data types (e.g., `int` in df1 and `str` in df2), causing 0 matching rows. Ensure key dtypes match!

13. ONE INTERVIEW QUESTION:
    Question: What is the default join type in `pd.merge()`?
    Answer: The default join type is `'inner'`.

14. SUMMARY:
   `pd.merge()` joins DataFrames side-by-side using key columns with `inner`, `left`, `right`, or `outer` join rules.
"""

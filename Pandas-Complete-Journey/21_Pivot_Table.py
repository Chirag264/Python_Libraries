r"""
===============================================================================
PANDAS COMPLETE JOURNEY: 21_Pivot_Table.py
===============================================================================
Lesson 21: Creating Pivot Tables (pd.pivot_table)
===============================================================================

1. TOPIC NAME:
   Pivot Tables (`df.pivot_table()`, `index`, `columns`, `values`, `aggfunc`)

2. SIMPLE EXPLANATION:
   A Pivot Table transforms long tabular data into a compact summary matrix table. 
   It organizes row categories (`index`), column headers (`columns`), metric values (`values`), 
   and calculates aggregate statistics (`aggfunc='mean'` or `'sum'`).

3. WHY DO WE USE IT?
   Pivot tables make multi-dimensional summary reports easy to read, such as analyzing 
   Sales by Region across quarters or Revenue by Product across regions.

4. REAL-LIFE EXAMPLE:
   Using Excel Pivot Tables to summarize total sales by Product Type (rows) and Country (columns).

5. SYNTAX:
   df.pivot_table(index='Row_Col', columns='Col_Col', values='Val_Col', aggfunc='sum')

6. ONE EASY PROGRAM:
"""

import pandas as pd

# Sales Transactions Dataset
data = {
    'Region': ['North', 'North', 'South', 'South', 'North'],
    'Product': ['Laptop', 'Phone', 'Laptop', 'Phone', 'Phone'],
    'Sales': [1000, 500, 1200, 600, 550]
}
df = pd.DataFrame(data)

print("Original Sales Data:\n", df)

# Create Pivot Table: Region as Rows, Product as Columns, Sum of Sales as Values
pivot = df.pivot_table(index='Region', columns='Product', values='Sales', aggfunc='sum', fill_value=0)

print("\nPivot Table (Sales Summary by Region & Product):\n", pivot)

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `index='Region'`: Places Region names (`North`, `South`) as row labels.
   - `columns='Product'`: Places Product names (`Laptop`, `Phone`) as column headers.
   - `values='Sales'`: Specifies `'Sales'` as the target numerical value.
   - `aggfunc='sum'`: Sums up sales values per cell.
   - `fill_value=0`: Replaces `NaN` with 0 if a Region-Product combination has no transactions.

8. SHOW THE OUTPUT:
   Original Sales Data:
     Region Product  Sales
   0  North  Laptop   1000
   1  North   Phone    500
   2  South  Laptop   1200
   3  South   Phone    600
   4  North   Phone    550

   Pivot Table (Sales Summary by Region & Product):
   Product  Laptop  Phone
   Region                
   North      1000   1050
   South      1200    600

9. EXPLAIN THE OUTPUT:
   North sold $1000 of Laptops and $1050 (500+550) of Phones. South sold $1200 of Laptops and $600 of Phones.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Pivot table calculating average sales using aggfunc='mean'.
    pivot_mean = df.pivot_table(index='Region', columns='Product', values='Sales', aggfunc='mean')
    print("Average Sales Pivot:\n", pivot_mean)

11. ONE SMALL CHALLENGE:
    Add row and column total margins to the pivot table using `margins=True`.

12. COMMON MISTAKE:
    Confusing `pivot()` and `pivot_table()`. `pivot()` throws errors when duplicate index-column combinations exist. Always use `pivot_table()` which supports aggregation functions!

13. ONE INTERVIEW QUESTION:
    Question: What is the purpose of `margins=True` in `pd.pivot_table()`?
    Answer: Setting `margins=True` adds Total summary rows and columns (grand totals) to the output pivot table.

14. SUMMARY:
   `pd.pivot_table()` reshapes flat tables into 2D summary matrix reports with custom row/column categories and aggregation rules.
"""

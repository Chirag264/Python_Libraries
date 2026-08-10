r"""
===============================================================================
PANDAS COMPLETE JOURNEY: 17_Mathematical_Operations.py
===============================================================================
Lesson 17: Mathematical & Summary Statistical Operations
===============================================================================

1. TOPIC NAME:
   Mathematical & Summary Statistics (`sum()`, `mean()`, `std()`, `cumsum()`)

2. SIMPLE EXPLANATION:
   Pandas provides vectorized statistical methods that run across entire DataFrame columns or rows. 
   We can calculate total revenue (`sum()`), average score (`mean()`), data variance (`std()`), 
   or running totals (`cumsum()`) with single-line commands.

3. WHY DO WE USE IT?
   Summarizing data metrics is the core objective of business intelligence and exploratory data analysis.

4. REAL-LIFE EXAMPLE:
   Calculating the total daily sales revenue at a supermarket checkout register.

5. SYNTAX:
   df['Col'].sum()
   df['Col'].mean()
   df['Col'].std()
   df['Col'].cumsum()

6. ONE EASY PROGRAM:
"""

import pandas as pd

# Sales Transactions Dataset
data = {
    'Transaction_ID': [1, 2, 3, 4],
    'Amount': [100, 250, 150, 300]
}
df = pd.DataFrame(data)

print("Transactions DataFrame:\n", df)

# 1. Summary Metrics
total_sales = df['Amount'].sum()
average_sale = df['Amount'].mean()
max_sale = df['Amount'].max()

print(f"\nTotal Revenue ($)  : {total_sales}")
print(f"Average Sale ($)   : {average_sale}")
print(f"Max Sale ($)       : {max_sale}")

# 2. Cumulative Sum (Running Total)
df['Running_Total'] = df['Amount'].cumsum()
print("\nDataFrame with Cumulative Sum:\n", df)

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `df['Amount'].sum()`: Adds all values in column `'Amount'` `(100+250+150+300 = 800)`.
   - `df['Amount'].mean()`: Calculates average transaction value `(800 / 4 = 200.0)`.
   - `df['Amount'].max()`: Returns highest sale value `300`.
   - `df['Amount'].cumsum()`: Calculates running total down the column: `[100, 350, 500, 800]`.

8. SHOW THE OUTPUT:
   Transactions DataFrame:
      Transaction_ID  Amount
   0               1     100
   1               2     250
   2               3     150
   3               4     300

   Total Revenue ($)  : 800
   Average Sale ($)   : 200.0
   Max Sale ($)       : 300

   DataFrame with Cumulative Sum:
      Transaction_ID  Amount  Running_Total
   0               1     100            100
   1               2     250            350
   2               3     150            500
   3               4     300            800

9. EXPLAIN THE OUTPUT:
   Total revenue is $800, average transaction is $200, and `Running_Total` calculates cumulative total at each row.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Calculate standard deviation of Amount column.
    print("Sales Std Dev:", round(df['Amount'].std(), 2))

11. ONE SMALL CHALLENGE:
    Calculate the cumulative product of numbers `[1, 2, 3, 4]` using `.cumprod()`.

12. COMMON MISTAKE:
    Expecting `.mean()` to include `NaN` values. By default, Pandas statistical methods automatically ignore `NaN` values (`skipna=True`).

13. ONE INTERVIEW QUESTION:
    Question: How do you calculate summary statistics across rows instead of columns in a DataFrame?
    Answer: By passing `axis=1` to the statistical method, for example: `df.sum(axis=1)`.

14. SUMMARY:
   `sum()`, `mean()`, `std()`, `max()`, and `cumsum()` compute vectorized mathematical summaries across DataFrame series.
"""

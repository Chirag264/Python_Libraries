r"""
===============================================================================
PANDAS COMPLETE JOURNEY: 27_Mini_Project.py
===============================================================================
Lesson 27: Capstone Mini Projects (E-Commerce Sales & Corporate Salary Engine)
===============================================================================

1. TOPIC NAME:
   Pandas Data Science Capstone Mini Projects

2. SIMPLE EXPLANATION:
   In this final lesson, we combine all Pandas techniques learned throughout the course 
   (DataFrame creation, missing data imputation, string cleaning, conditional filtering, 
   `groupby` aggregations, date processing, and pivot tables) into two end-to-end mini projects.

3. WHY DO WE USE IT?
   Building complete data pipelines prepares you for real-world Data Analyst internships, 
   Kaggle competitions, and production Machine Learning feature engineering tasks.

4. REAL-LIFE EXAMPLE:
   - Project 1: E-Commerce Store Manager building an automated sales performance & revenue pipeline.
   - Project 2: HR Manager analyzing corporate salary distributions and department headcounts.

5. SYNTAX:
   End-to-end Pandas data processing workflows combining `.fillna()`, `.str`, `.groupby()`, `.pivot_table()`.

6. ONE EASY PROGRAM:
"""

import pandas as pd
import numpy as np

print("=================================================================")
print("  PROJECT 1: E-COMMERCE SALES PERFORMANCE PIPELINE")
print("=================================================================")

# Raw E-Commerce Transactions Dataset
raw_sales = {
    'Order_ID': [1001, 1002, 1003, 1004, 1005],
    'Customer': [' Alice ', 'BOB', 'charlie', 'David', 'Alice'],
    'Category': ['Tech', 'Home', 'Tech', 'Tech', 'Home'],
    'Price': [1000, 200, 800, np.nan, 300],
    'Qty': [1, 2, 1, 3, 4]
}
df_sales = pd.DataFrame(raw_sales)

print("--- 1. Raw Sales Data ---")
print(df_sales)

# Data Cleaning Pipeline
df_sales['Customer'] = df_sales['Customer'].str.strip().str.title()
median_price = df_sales['Price'].median()
df_sales['Price'] = df_sales['Price'].fillna(median_price)
df_sales['Total_Revenue'] = df_sales['Price'] * df_sales['Qty']

print("\n--- 2. Cleaned Sales Pipeline Output ---")
print(df_sales[['Order_ID', 'Customer', 'Category', 'Price', 'Qty', 'Total_Revenue']])

# Category Revenue Summary
category_summary = df_sales.groupby('Category')['Total_Revenue'].agg(['sum', 'mean', 'count']).reset_index()
print("\n--- 3. Category Revenue Summary ---")
print(category_summary)


print("\n=================================================================")
print("  PROJECT 2: CORPORATE EMPLOYEE SALARY & DEPARTMENT ANALYTICS")
print("=================================================================")

# HR Employee Dataset
hr_data = {
    'Emp_ID': [1, 2, 3, 4, 5, 6],
    'Name': ['Anna', 'Brian', 'Claire', 'Dan', 'Ella', 'Frank'],
    'Dept': ['IT', 'HR', 'IT', 'Finance', 'Finance', 'IT'],
    'Salary': [85000, 50000, 92000, 65000, 70000, 88000],
    'Experience_Years': [5, 2, 8, 3, 4, 6]
}
df_hr = pd.DataFrame(hr_data)

# 1. Flag High Earners (Salary > 75000)
df_hr['High_Earner'] = df_hr['Salary'] > 75000

# 2. Department Salary Statistics Pivot Table
dept_pivot = df_hr.pivot_table(index='Dept', values=['Salary', 'Experience_Years'], aggfunc={'Salary': ['mean', 'max'], 'Experience_Years': 'mean'})
print("\n--- 1. HR Department Analytics Pivot Table ---\n", dept_pivot)

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `df_sales['Customer'].str.strip().str.title()`: Cleans customer name casing and whitespace.
   - `df_sales['Price'].fillna(median_price)`: Imputes missing price using median value.
   - `df_sales['Price'] * df_sales['Qty']`: Calculates total transaction revenue.
   - `df_sales.groupby('Category')['Total_Revenue'].agg(...)`: Evaluates category sales sum, average, and item count.
   - `df_hr.pivot_table(...)`: Computes department salary metrics and average experience years in a single summary table.

8. SHOW THE OUTPUT:
   =================================================================
     PROJECT 1: E-COMMERCE SALES PERFORMANCE PIPELINE
   =================================================================
   --- 1. Raw Sales Data ---
      Order_ID Customer Category   Price  Qty
   0      1001   Alice      Tech  1000.0    1
   1      1002      BOB     Home   200.0    2
   2      1003  charlie     Tech   800.0    1
   3      1004    David     Tech     NaN    3
   4      1005    Alice     Home   300.0    4

   --- 2. Cleaned Sales Pipeline Output ---
      Order_ID Customer Category   Price  Qty  Total_Revenue
   0      1001    Alice     Tech  1000.0    1         1000.0
   1      1002      Bob     Home   200.0    2          400.0
   2      1003  Charlie     Tech   800.0    1          800.0
   3      1004    David     Tech   550.0    3         1650.0
   4      1005    Alice     Home   300.0    4         1200.0

   --- 3. Category Revenue Summary ---
     Category     sum         mean  count
   0     Home  1600.0   800.000000      2
   1     Tech  3450.0  1150.000000      3

   =================================================================
     PROJECT 2: CORPORATE EMPLOYEE SALARY & DEPARTMENT ANALYTICS
   =================================================================
   --- 1. HR Department Analytics Pivot Table ---
                Experience_Years Salary       
                           mean    max   mean
   Dept                                      
   Finance                  3.5  70000  67500
   HR                       2.0  50000  50000
   IT                       6.3  92000  88333

9. EXPLAIN THE OUTPUT:
   Project 1 cleaned customer names, imputed missing prices, and generated a category revenue summary (Tech: $3450, Home: $1600). 
   Project 2 computed department salary averages (IT: $88,333, Finance: $67,500, HR: $50,000).

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Filter top earners in IT department.
    it_top = df_hr[(df_hr['Dept'] == 'IT') & (df_hr['High_Earner'])]
    print("Top IT Earners:\n", it_top[['Name', 'Salary']])

11. ONE SMALL CHALLENGE:
    Export the cleaned sales DataFrame `df_sales` to CSV format using `df_sales.to_csv('cleaned_sales.csv', index=False)`.

12. COMMON MISTAKE:
    Applying aggregation operations without cleaning missing values (`NaN`) first, leading to skewed group statistics.

13. ONE INTERVIEW QUESTION:
    Question: What are the main stages of a standard Pandas data cleaning pipeline?
    Answer: 1) Data Loading, 2) Data Inspection (`info()`, `describe()`), 3) Handling Missing Values & Duplicates, 4) String & Type Standardization, 5) Feature Engineering, and 6) Aggregation & Export.

14. SUMMARY:
   Combining data cleaning, text standardization, grouping, and pivot tables enables production-ready Data Science pipelines.
"""

r"""
===============================================================================
PANDAS COMPLETE JOURNEY: 09_Filtering_Data.py
===============================================================================
Lesson 9: Filtering Data (Boolean Masking, Logical Operators &, |, ~ and isin)
===============================================================================

1. TOPIC NAME:
   Conditional Data Filtering (`df[condition]`, `&`, `|`, `~`, `.isin()`)

2. SIMPLE EXPLANATION:
   Filtering means extracting rows from a DataFrame that satisfy specific rules or conditions. 
   We write conditions inside square brackets `df[df['Age'] > 25]`. 
   For multiple conditions, we use `&` (AND), `|` (OR), `~` (NOT), and wrap each condition in parentheses `()`.

3. WHY DO WE USE IT?
   In real analysis, we rarely look at all data. We filter to see specific subsets, 
   such as customers who spent > $100 or employees in the 'IT' department.

4. REAL-LIFE EXAMPLE:
   Using search filters on Amazon to show only laptops with rating > 4.5 stars and price < $1000.

5. SYNTAX:
   df[df['Col'] > value]
   df[(cond1) & (cond2)]
   df[df['Col'].isin(['Val1', 'Val2'])]

6. ONE EASY PROGRAM:
"""

import pandas as pd

# Creating an Employee Dataset
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David'],
    'Department': ['IT', 'HR', 'IT', 'Finance'],
    'Salary': [70000, 45000, 85000, 60000]
}
df = pd.DataFrame(data)

print("Full DataFrame:\n", df)

# 1. Single condition: Salary > 50000
high_salary = df[df['Salary'] > 50000]
print("\n1. Employees with Salary > 50000:\n", high_salary)

# 2. Multiple conditions (AND &): Department == 'IT' AND Salary > 75000
it_high = df[(df['Department'] == 'IT') & (df['Salary'] > 75000)]
print("\n2. IT Department & Salary > 75000:\n", it_high)

# 3. Filtering using .isin()
finance_hr = df[df['Department'].isin(['HR', 'Finance'])]
print("\n3. Employees in HR or Finance:\n", finance_hr)

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `df['Salary'] > 50000`: Evaluates to a boolean Series `[True, False, True, True]`.
   - `df[df['Salary'] > 50000]`: Passes the boolean mask to `df`, keeping only rows where condition is `True`.
   - `(df['Department'] == 'IT') & (df['Salary'] > 75000)`: Combines two boolean conditions using `&` (AND).
   - `df['Department'].isin(['HR', 'Finance'])`: Filters rows where `Department` matches any value in the list `['HR', 'Finance']`.

8. SHOW THE OUTPUT:
   Full DataFrame:
          Name Department  Salary
   0     Alice         IT   70000
   1       Bob         HR   45000
   2   Charlie         IT   85000
   3     David    Finance   60000

   1. Employees with Salary > 50000:
          Name Department  Salary
   0     Alice         IT   70000
   2   Charlie         IT   85000
   3     David    Finance   60000

   2. IT Department & Salary > 75000:
          Name Department  Salary
   2   Charlie         IT   85000

   3. Employees in HR or Finance:
        Name Department  Salary
   1     Bob         HR   45000
   3   David    Finance   60000

9. EXPLAIN THE OUTPUT:
   The output shows rows matching the exact criteria: high earners, IT high earners, and HR/Finance department staff.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Filter employees NOT in IT department using ~ operator.
    not_it = df[~(df['Department'] == 'IT')]
    print("Non-IT Employees:\n", not_it)

11. ONE SMALL CHALLENGE:
    Filter the DataFrame for employees whose Salary is between 50000 and 75000 (inclusive).

12. COMMON MISTAKE:
    Using Python `and` / `or` keywords instead of Pandas `&` / `|`, or forgetting parentheses around conditions `df[df['A']>5 & df['B']>5]` (causes `ValueError`). Always wrap conditions in parentheses `(cond1) & (cond2)`.

13. ONE INTERVIEW QUESTION:
    Question: Why must we use bitwise operators (`&`, `|`) instead of Python keywords (`and`, `or`) when filtering Pandas DataFrames?
    Answer: Python `and`/`or` evaluate truth values for single scalars, whereas Pandas `&`/`|` execute element-wise vector operations across entire Series arrays.

14. SUMMARY:
   `df[condition]` filters rows based on boolean logical rules (`&`, `|`, `~`, `.isin()`).
"""

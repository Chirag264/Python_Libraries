r"""
===============================================================================
PANDAS COMPLETE JOURNEY: 23_Date_Time.py
===============================================================================
Lesson 23: Handling Date & Time Data (pd.to_datetime, .dt accessor)
===============================================================================

1. TOPIC NAME:
   Date & Time Operations (`pd.to_datetime()`, `.dt.year`, `.dt.month`, `.dt.day_name()`)

2. SIMPLE EXPLANATION:
   Date columns in raw datasets are often loaded as plain strings (text). 
   `pd.to_datetime()` converts string columns into real Pandas datetime objects. 
   The `.dt` accessor allows us to extract the year, month, day, or day of the week effortlessly.

3. WHY DO WE USE IT?
   Time-series analysis relies on date features: filtering by year, 
   calculating monthly sales trends, or grouping transactions by day of the week.

4. REAL-LIFE EXAMPLE:
   Extracting the day of the week (e.g., 'Friday') from timestamp column `2026-08-04` to see which day brings the most sales.

5. SYNTAX:
   df['Date'] = pd.to_datetime(df['Date'])
   df['Year'] = df['Date'].dt.year
   df['Month'] = df['Date'].dt.month
   df['Day_Name'] = df['Date'].dt.day_name()

6. ONE EASY PROGRAM:
"""

import pandas as pd

# Raw Transactions Dataset with text dates
data = {
    'Transaction_ID': [101, 102, 103],
    'Date_String': ['2026-01-15', '2026-06-20', '2026-12-25'],
    'Amount': [150, 300, 450]
}
df = pd.DataFrame(data)

print("Original DataFrame:\n", df)
print("Original Date Column Type:", df['Date_String'].dtype)

# 1. Convert text date column to datetime object
df['Date'] = pd.to_datetime(df['Date_String'])

# 2. Extract Year, Month, and Day Name using .dt accessor
df['Year'] = df['Date'].dt.year
df['Month'] = df['Date'].dt.month
df['Day_Name'] = df['Date'].dt.day_name()

print("\nUpdated DataFrame with Date Features:\n", df[['Date', 'Year', 'Month', 'Day_Name']])
print("New Date Column Type:", df['Date'].dtype)

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `pd.to_datetime(df['Date_String'])`: Parses text date strings into Pandas `datetime64[ns]` objects.
   - `df['Date'].dt.year`: Extracts 4-digit year (`2026`).
   - `df['Date'].dt.month`: Extracts month integer (`1, 6, 12`).
   - `df['Date'].dt.day_name()`: Returns weekday name (`'Thursday'`, `'Saturday'`, `'Friday'`).

8. SHOW THE OUTPUT:
   Original DataFrame:
      Transaction_ID Date_String  Amount
   0             101  2026-01-15     150
   1             102  2026-06-20     300
   2             103  2026-12-25     450
   Original Date Column Type: object

   Updated DataFrame with Date Features:
           Date  Year  Month  Day_Name
   0 2026-01-15  2026      1  Thursday
   1 2026-06-20  2026      6  Saturday
   2 2026-12-25  2026     12    Friday
   New Date Column Type: datetime64[ns]

9. EXPLAIN THE OUTPUT:
   Text date strings were successfully converted into datetime objects, enabling extraction of year, month, and day names.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Filter transactions that occurred in December (Month == 12).
    december_sales = df[df['Date'].dt.month == 12]
    print("December Sales:\n", december_sales[['Date', 'Amount']])

11. ONE SMALL CHALLENGE:
    Calculate the difference in days between two date columns using `(df['End_Date'] - df['Start_Date']).dt.days`.

12. COMMON MISTAKE:
    Forgetting to call `pd.to_datetime()` before using `.dt` accessor, which throws `AttributeError: Can only use .dt accessor with datetimelike values`.

13. ONE INTERVIEW QUESTION:
    Question: How do you parse custom date string formats (e.g. `'15/01/2026'`) using `pd.to_datetime()`?
    Answer: By passing the `format` parameter, for example: `pd.to_datetime(df['Date'], format='%d/%m/%Y')`.

14. SUMMARY:
   `pd.to_datetime()` converts text columns to datetime objects, unlocking the `.dt` accessor (`year`, `month`, `day_name()`).
"""

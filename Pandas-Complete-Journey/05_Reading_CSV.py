r"""
===============================================================================
PANDAS COMPLETE JOURNEY: 05_Reading_CSV.py
===============================================================================
Lesson 5: Reading CSV Files with pd.read_csv()
===============================================================================

1. TOPIC NAME:
   Reading CSV Files (`pd.read_csv`, `sep`, `usecols`, `index_col`)

2. SIMPLE EXPLANATION:
   CSV (Comma Separated Values) is the most common file format for storing tabular data. 
   Pandas provides `pd.read_csv()` to open and load CSV files directly into a DataFrame 
   in a single line of code.

3. WHY DO WE USE IT?
   Instead of manually parsing text files line-by-line, `pd.read_csv()` automatically 
   detects headers, parses data types, handles delimiters, and creates a DataFrame.

4. REAL-LIFE EXAMPLE:
   Opening a downloaded sales spreadsheet `.csv` file in Excel or Google Sheets.

5. SYNTAX:
   df = pd.read_csv('filename.csv', sep=',', usecols=['Col1', 'Col2'])

6. ONE EASY PROGRAM:
"""

import pandas as pd
from io import StringIO

# Creating inline sample CSV text data to make code 100% runnable without external files
csv_data = """ID,Name,Age,Salary
101,Alice,25,50000
102,Bob,30,60000
103,Charlie,35,75000"""

# Reading CSV data using StringIO to simulate reading a .csv file on disk
df = pd.read_csv(StringIO(csv_data), usecols=['Name', 'Salary'])

print("Loaded DataFrame from CSV:\n", df)
print("\nDataFrame Info:")
print("Rows & Cols:", df.shape)

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `from io import StringIO`: Allows parsing text strings as if they were actual files on disk.
   - `csv_data = 'ID,Name...'`: Defines inline CSV data formatted with comma separators and headers.
   - `pd.read_csv(..., usecols=['Name', 'Salary'])`: Reads the CSV file and selects ONLY specified columns `Name` and `Salary`.

8. SHOW THE OUTPUT:
   Loaded DataFrame from CSV:
           Name  Salary
   0      Alice   50000
   1        Bob   60000
   2    Charlie   75000

   DataFrame Info:
   Rows & Cols: (3, 2)

9. EXPLAIN THE OUTPUT:
   Pandas read the comma-separated data and constructed a 3-row, 2-column DataFrame containing `Name` and `Salary`.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Read CSV with index_col='ID'.
    df_id = pd.read_csv(StringIO(csv_data), index_col='ID')
    print("DataFrame with ID as Row Index:\n", df_id)

11. ONE SMALL CHALLENGE:
    Use `pd.read_csv()` with parameter `nrows=2` to read only the first 2 rows of data.

12. COMMON MISTAKE:
    Getting a `FileNotFoundError` when specifying an incorrect file path to `pd.read_csv('data.csv')`. Always ensure file path and working directory match!

13. ONE INTERVIEW QUESTION:
    Question: How do you handle custom delimiters (e.g. tab `\t` or pipe `|`) in `pd.read_csv()`?
    Answer: By passing the `sep` parameter, for example `pd.read_csv('data.txt', sep='|')` or `sep='\t'`.

14. SUMMARY:
   `pd.read_csv()` loads CSV files into DataFrames with options for custom delimiters, column selection (`usecols`), and index assignment (`index_col`).
"""

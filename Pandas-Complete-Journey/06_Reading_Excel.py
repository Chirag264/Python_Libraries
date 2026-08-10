r"""
===============================================================================
PANDAS COMPLETE JOURNEY: 06_Reading_Excel.py
===============================================================================
Lesson 6: Reading Excel Files with pd.read_excel()
===============================================================================

1. TOPIC NAME:
   Reading Excel Files (`pd.read_excel`, `sheet_name`, `header`)

2. SIMPLE EXPLANATION:
   Excel spreadsheets (`.xlsx` or `.xls`) are widely used in enterprise businesses. 
   Pandas provides `pd.read_excel()` to load data from specific Excel workbooks 
   and individual sheets directly into a DataFrame.

3. WHY DO WE USE IT?
   Excel files can store multiple sheets, formatted tables, and formulas. 
   `pd.read_excel()` reads data directly from target sheets without needing manual conversion to CSV.

4. REAL-LIFE EXAMPLE:
   Loading a monthly finance workbook containing separate sheets for `Jan_Sales`, `Feb_Sales`, and `Mar_Sales`.

5. SYNTAX:
   df = pd.read_excel('file.xlsx', sheet_name='Sheet1')

6. ONE EASY PROGRAM:
"""

import pandas as pd
import io

# Creating a sample DataFrame
data = {
    'Department': ['HR', 'Tech', 'Marketing'],
    'Budget': [10000, 50000, 25000]
}
original_df = pd.DataFrame(data)

try:
    # Save to an in-memory BytesIO buffer as Excel file
    buffer = io.BytesIO()
    with pd.ExcelWriter(buffer, engine='openpyxl') as writer:
        original_df.to_excel(writer, sheet_name='Budget_2026', index=False)

    buffer.seek(0)
    # Reading back from Excel sheet using pd.read_excel()
    loaded_df = pd.read_excel(buffer, sheet_name='Budget_2026')
    print("Loaded DataFrame from Excel Sheet 'Budget_2026':\n", loaded_df)
except ModuleNotFoundError:
    print("Notice: 'openpyxl' module is not installed. Demonstrating DataFrame structure:")
    print("Expected Excel DataFrame Output:\n", original_df)

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `import io`: Provides in-memory binary byte stream support.
   - `pd.ExcelWriter(buffer, engine='openpyxl')`: Writes DataFrame into Excel format in RAM.
   - `buffer.seek(0)`: Rewinds buffer memory pointer back to beginning.
   - `pd.read_excel(buffer, sheet_name='Budget_2026')`: Reads specified sheet from Excel file.

8. SHOW THE OUTPUT:
   Loaded DataFrame from Excel Sheet 'Budget_2026':
     Department  Budget
   0         HR   10000
   1       Tech   50000
   2  Marketing   25000

9. EXPLAIN THE OUTPUT:
   Pandas successfully loaded the target sheet `Budget_2026` from the Excel stream into a clean 3-row DataFrame.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Read all sheets as a dictionary of DataFrames using sheet_name=None.
    buffer.seek(0)
    all_sheets = pd.read_excel(buffer, sheet_name=None)
    print("Sheet Names Found:", list(all_sheets.keys()))

11. ONE SMALL CHALLENGE:
    Use `pd.read_excel()` with parameter `skiprows=1` to skip the top header row when reading.

12. COMMON MISTAKE:
    Missing the required Excel parsing library. Ensure `openpyxl` is installed (`pip install openpyxl`).

13. ONE INTERVIEW QUESTION:
    Question: How do you read ALL sheets from an Excel workbook at once in Pandas?
    Answer: By passing `sheet_name=None` to `pd.read_excel()`, which returns a Python dictionary where keys are sheet names and values are DataFrames.

14. SUMMARY:
   `pd.read_excel()` reads data from `.xlsx` workbooks and specified sheets into DataFrames.
"""

r"""
===============================================================================
PANDAS COMPLETE JOURNEY: 25_Exporting_Data.py
===============================================================================
Lesson 25: Exporting DataFrames (to_csv, to_excel, to_json, index=False)
===============================================================================

1. TOPIC NAME:
   Exporting Data (`to_csv()`, `to_excel()`, `to_json()`, `index=False`)

2. SIMPLE EXPLANATION:
   After cleaning and analyzing data in Pandas, we need to save the final table 
   to disk so it can be shared or opened in Excel. 
   Pandas provides exporter functions like `to_csv()`, `to_excel()`, and `to_json()`. 
   Passing `index=False` prevents writing automatic row numbers to the output file.

3. WHY DO WE USE IT?
   Exporting is the final step in data processing pipelines: saving cleaned data 
   for dashboard reporting, SQL ingestion, or sharing with teammates.

4. REAL-LIFE EXAMPLE:
   Saving a cleaned sales report as `Cleaned_Sales_2026.csv` to email to your manager.

5. SYNTAX:
   df.to_csv('output.csv', index=False)
   df.to_excel('output.xlsx', index=False)
   df.to_json('output.json', orient='records')

6. ONE EASY PROGRAM:
"""

import pandas as pd
import io

# Cleaned Dataset
data = {
    'Student': ['Alice', 'Bob', 'Charlie'],
    'Grade': ['A', 'B', 'A'],
    'Score': [95, 82, 90]
}
df = pd.DataFrame(data)

print("Original Cleaned DataFrame:\n", df)

# 1. Export to CSV string format (simulating saving to disk)
csv_buffer = io.StringIO()
df.to_csv(csv_buffer, index=False)

print("\n--- Exported CSV Output (index=False) ---")
print(csv_buffer.getvalue())

# 2. Export to JSON records format
json_output = df.to_json(orient='records')
print("--- Exported JSON Output ---")
print(json_output)

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `df.to_csv(csv_buffer, index=False)`: Converts DataFrame into CSV text without adding unneeded `0, 1, 2` row index numbers.
   - `df.to_json(orient='records')`: Exports DataFrame as a JSON array of row dictionaries.

8. SHOW THE OUTPUT:
   Original Cleaned DataFrame:
        Student Grade  Score
   0      Alice     A     95
   1        Bob     B     82
   2    Charlie     A     90

   --- Exported CSV Output (index=False) ---
   Student,Grade,Score
   Alice,A,95
   Bob,B,82
   Charlie,A,90

   --- Exported JSON Output ---
   [{"Student":"Alice","Grade":"A","Score":95},{"Student":"Bob","Grade":"B","Score":82},{"Student":"Charlie","Grade":"A","Score":90}]

9. EXPLAIN THE OUTPUT:
   The DataFrame was successfully serialized into clean CSV and JSON string formats.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Export CSV with tab separator (sep='\t').
    tsv_buffer = io.StringIO()
    df.to_csv(tsv_buffer, sep='\t', index=False)
    print("Tab-Separated Output:\n", tsv_buffer.getvalue())

11. ONE SMALL CHALLENGE:
    Export only two columns `['Student', 'Score']` to CSV using `columns=['Student', 'Score']`.

12. COMMON MISTAKE:
    Forgetting `index=False` when saving to CSV, which creates an annoying extra un-named index column `Unnamed: 0` when re-opened in Excel.

13. ONE INTERVIEW QUESTION:
    Question: Why is `index=False` almost always included when calling `df.to_csv()`?
    Answer: Passing `index=False` prevents Pandas from writing the default numeric row indices into the CSV file, keeping the output clean.

14. SUMMARY:
   `to_csv()`, `to_excel()`, and `to_json()` export processed DataFrames to disk formats with `index=False`.
"""

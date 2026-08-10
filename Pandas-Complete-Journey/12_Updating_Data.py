r"""
===============================================================================
PANDAS COMPLETE JOURNEY: 12_Updating_Data.py
===============================================================================
Lesson 12: Updating Values & Renaming Headers (.loc, .replace, .rename)
===============================================================================

1. TOPIC NAME:
   Updating Data (`.loc[]`, `.replace()`, `.rename()`)

2. SIMPLE EXPLANATION:
   Data cleaning often requires modifying specific cells, replacing wrong values, 
   or renaming column headers. We use `.loc[row, col] = new_val` to update cell values, 
   `.replace(old, new)` to swap values, and `.rename(columns={...})` to rename column headers.

3. WHY DO WE USE IT?
   Raw datasets frequently contain typos, outdated names, or inconsistent labels 
   that must be corrected before building Machine Learning models.

4. REAL-LIFE EXAMPLE:
   Correcting a customer's misspelled address or updating a product price in a database.

5. SYNTAX:
   df.loc[condition_or_index, 'Col'] = new_value
   df.replace(to_replace=old_val, value=new_val)
   df.rename(columns={'old_name': 'new_name'})

6. ONE EASY PROGRAM:
"""

import pandas as pd

# Creating a Sample Customer Dataset
data = {
    'Customer_Name': ['Alice', 'Bob', 'Charly'],
    'Status': ['Pending', 'Pending', 'Delivered'],
    'Amount': [100, 200, 150]
}
df = pd.DataFrame(data)

print("Original DataFrame:\n", df)

# 1. Update specific cell using .loc: Fix typo 'Charly' -> 'Charlie'
df.loc[2, 'Customer_Name'] = 'Charlie'

# 2. Replace values: Change 'Pending' -> 'Processing'
df['Status'] = df['Status'].replace('Pending', 'Processing')

# 3. Rename column header: 'Customer_Name' -> 'Name'
df = df.rename(columns={'Customer_Name': 'Name', 'Amount': 'Price'})

print("\nUpdated DataFrame:\n", df)

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `df.loc[2, 'Customer_Name'] = 'Charlie'`: Updates row index 2, column `'Customer_Name'` to `'Charlie'`.
   - `df['Status'].replace('Pending', 'Processing')`: Swaps every occurrence of `'Pending'` with `'Processing'`.
   - `df.rename(columns={'Customer_Name': 'Name', 'Amount': 'Price'})`: Renames specified column headers using a dictionary map.

8. SHOW THE OUTPUT:
   Original DataFrame:
     Customer_Name     Status  Amount
   0         Alice    Pending     100
   1           Bob    Pending     200
   2        Charly  Delivered     150

   Updated DataFrame:
          Name      Status  Price
   0     Alice  Processing    100
   1       Bob  Processing    200
   2   Charlie   Delivered    150

9. EXPLAIN THE OUTPUT:
   The typo 'Charly' was fixed, status 'Pending' was updated to 'Processing', and column headers were cleanly renamed.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Double the price of item where Name == 'Alice'.
    df.loc[df['Name'] == 'Alice', 'Price'] = df.loc[df['Name'] == 'Alice', 'Price'] * 2
    print("Updated Alice Price:\n", df)

11. ONE SMALL CHALLENGE:
    Use `.replace()` to convert status `'Delivered'` to `'Completed'`.

12. COMMON MISTAKE:
    Forgetting to reassign the result or set `inplace=True` when using `.rename()`, causing column names to remain unchanged.

13. ONE INTERVIEW QUESTION:
    Question: What is the recommended way to update values in a DataFrame based on a boolean condition?
    Answer: Using `.loc[condition, column_name] = new_value`.

14. SUMMARY:
   Cell values and column headers can be updated safely using `.loc[]`, `.replace()`, and `.rename()`.
"""

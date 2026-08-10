r"""
===============================================================================
PANDAS COMPLETE JOURNEY: 11_Adding_Columns.py
===============================================================================
Lesson 11: Adding & Inserting Columns in a DataFrame
===============================================================================

1. TOPIC NAME:
   Adding New Columns (`df['New_Col'] = values`, `df.insert()`)

2. SIMPLE EXPLANATION:
   Adding a column means attaching a new Series of data to an existing DataFrame. 
   We can add a column using simple square bracket assignment `df['Total'] = df['Price'] * df['Qty']`, 
   or insert it at a specific column position using `df.insert(loc, name, value)`.

3. WHY DO WE USE IT?
   Feature engineering in Machine Learning requires creating new calculated columns, 
   such as Total Price, Tax Amount, or Normalization Ratios.

4. REAL-LIFE EXAMPLE:
   Adding a "Total Due" column to a shopping receipt by multiplying Price by Quantity.

5. SYNTAX:
   df['New_Column'] = list_or_series
   df.insert(loc=position_index, column='New_Col_Name', value=data)

6. ONE EASY PROGRAM:
"""

import pandas as pd

# Initial Grocery Store Dataset
data = {
    'Item': ['Apple', 'Banana', 'Orange'],
    'Price': [2.0, 1.0, 1.5],
    'Quantity': [5, 10, 8]
}
df = pd.DataFrame(data)

print("Original DataFrame:\n", df)

# 1. Adding a calculated column: Total_Cost = Price * Quantity
df['Total_Cost'] = df['Price'] * df['Quantity']

# 2. Adding a constant column
df['Store'] = 'SuperMart'

# 3. Inserting a column at specific position (index 0)
df.insert(loc=0, column='Item_ID', value=[101, 102, 103])

print("\nUpdated DataFrame with New Columns:\n", df)

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `df['Total_Cost'] = df['Price'] * df['Quantity']`: Multiplies `Price` and `Quantity` element-wise and creates new column `'Total_Cost'`.
   - `df['Store'] = 'SuperMart'`: Broadcasts scalar string `'SuperMart'` into a new column for all rows.
   - `df.insert(loc=0, column='Item_ID', value=[101, 102, 103])`: Inserts column `'Item_ID'` at index position 0 (the far left).

8. SHOW THE OUTPUT:
   Original DataFrame:
        Item  Price  Quantity
   0   Apple    2.0         5
   1  Banana    1.0        10
   2  Orange    1.5         8

   Updated DataFrame with New Columns:
      Item_ID    Item  Price  Quantity  Total_Cost      Store
   0      101   Apple    2.0         5        10.0  SuperMart
   1      102  Banana    1.0        10        10.0  SuperMart
   2      103  Orange    1.5         8        12.0  SuperMart

9. EXPLAIN THE OUTPUT:
   `Item_ID` was inserted at position 0, while `Total_Cost` and `Store` were appended to the right side of the DataFrame.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Add a 'Tax' column equal to Total_Cost * 0.10.
    df['Tax'] = df['Total_Cost'] * 0.10
    print("DataFrame with Tax:\n", df[['Item', 'Total_Cost', 'Tax']])

11. ONE SMALL CHALLENGE:
    Add a boolean column 'Discount_Eligible' that is True if `Total_Cost > 10.0` and False otherwise.

12. COMMON MISTAKE:
    Trying to pass a list whose length does not equal the number of rows in the DataFrame (`ValueError: Length of values does not match length of index`).

13. ONE INTERVIEW QUESTION:
    Question: How is `df.insert()` different from `df['new_col'] = value`?
    Answer: `df['new_col'] = value` always appends the new column at the end (far right), whereas `df.insert(loc, column, value)` lets you specify the exact column position index (`loc`).

14. SUMMARY:
   Columns can be appended using square bracket assignment or inserted at precise positions using `.insert()`.
"""

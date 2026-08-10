r"""
===============================================================================
PANDAS COMPLETE JOURNEY: 04_Creating_DataFrame.py
===============================================================================
Lesson 4: Different Ways to Create DataFrames
===============================================================================

1. TOPIC NAME:
   Creating DataFrames from Dictionaries, Lists, and NumPy Arrays

2. SIMPLE EXPLANATION:
   Data comes in many forms (Python lists, dictionaries, or NumPy matrices). 
   Pandas allows us to create DataFrames easily from any of these data sources 
   using `pd.DataFrame()`.

3. WHY DO WE USE IT?
   Depending on how data is fetched (e.g., from a JSON API, a Python list of dictionaries, 
   or a NumPy computation array), we need to construct a DataFrame table.

4. REAL-LIFE EXAMPLE:
   Filling out a printed table from handwritten notes, a list of student records, or a spreadsheet template.

5. SYNTAX:
   pd.DataFrame(dict_of_lists)
   pd.DataFrame(list_of_dicts)
   pd.DataFrame(numpy_2d_array, columns=['col1', 'col2'])

6. ONE EASY PROGRAM:
"""

import pandas as pd
import numpy as np

# Method 1: From a List of Dictionaries (API JSON style)
json_data = [
    {'Name': 'Alice', 'City': 'New York'},
    {'Name': 'Bob',   'City': 'London'}
]
df_dicts = pd.DataFrame(json_data)
print("DataFrame from List of Dicts:\n", df_dicts)

# Method 2: From a 2D NumPy Array
np_matrix = np.array([[10, 20], [30, 40]])
df_numpy = pd.DataFrame(np_matrix, columns=['Metric_A', 'Metric_B'])
print("\nDataFrame from NumPy Array:\n", df_numpy)

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `json_data = [...]`: Creates list of row dictionaries.
   - `pd.DataFrame(json_data)`: Converts list of dicts into DataFrame rows automatically matching keys as column headers.
   - `df_numpy = pd.DataFrame(np_matrix, columns=['Metric_A', 'Metric_B'])`: Converts 2D NumPy array to DataFrame and assigns custom column names.

8. SHOW THE OUTPUT:
   DataFrame from List of Dicts:
       Name      City
   0  Alice  New York
   1    Bob    London

   DataFrame from NumPy Array:
      Metric_A  Metric_B
   0        10        20
   1        30        40

9. EXPLAIN THE OUTPUT:
   Both construction methods successfully assemble clean 2D DataFrames with row indices and column headers.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Create a DataFrame from a list of lists [[1, 2], [3, 4]] with columns ['X', 'Y'].
    df_lists = pd.DataFrame([[1, 2], [3, 4]], columns=['X', 'Y'])
    print("DataFrame from List of Lists:\n", df_lists)

11. ONE SMALL CHALLENGE:
    Create a DataFrame from a dictionary containing 3 student names and their test scores.

12. COMMON MISTAKE:
    Forgetting to specify `columns` when converting a 2D NumPy array, resulting in default numeric column headers `0, 1, 2`.

13. ONE INTERVIEW QUESTION:
    Question: How does Pandas handle missing keys when creating a DataFrame from a list of dictionaries?
    Answer: Pandas automatically fills missing keys with `NaN` (Not a Number) values in rows where that key is absent.

14. SUMMARY:
   DataFrames can be constructed flexibly from dictionaries, lists of dictionaries, lists of lists, or NumPy arrays.
"""

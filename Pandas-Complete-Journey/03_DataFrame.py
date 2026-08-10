r"""
===============================================================================
PANDAS COMPLETE JOURNEY: 03_DataFrame.py
===============================================================================
Lesson 3: Understanding Pandas DataFrame (2D Tabular Data Structure)
===============================================================================

1. TOPIC NAME:
   Pandas DataFrame Structure (Rows, Columns & Index)

2. SIMPLE EXPLANATION:
   A DataFrame is a 2-dimensional table with rows and columns, similar to a spreadsheet or SQL table. 
   Each column in a DataFrame is a Pandas Series. 
   DataFrames have column names at the top and row indices on the left.

3. WHY DO WE USE IT?
   Real-world datasets have multiple columns (like Name, Age, Salary, Department). 
   DataFrames allow us to store and process heterogeneous data types in a single organized table.

4. REAL-LIFE EXAMPLE:
   An employee register table where each row is an employee and each column is an attribute (ID, Name, Role, Salary).

5. SYNTAX:
   df = pd.DataFrame(data, columns=[names], index=[row_labels])

6. ONE EASY PROGRAM:
"""

import pandas as pd

# Creating a DataFrame from a dictionary of lists
data = {
    'Employee': ['John', 'Sara', 'Mike'],
    'Department': ['HR', 'IT', 'Finance'],
    'Salary': [50000, 75000, 65000]
}

df = pd.DataFrame(data)

print("Employee DataFrame:\n", df)
print("\nDataFrame Shape (rows, cols):", df.shape)
print("Column Names               :", df.columns.tolist())

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `data = {...}`: Prepares dictionary with 3 keys (`Employee`, `Department`, `Salary`).
   - `df = pd.DataFrame(data)`: Converts dictionary into a 3-column table.
   - `df.shape`: Returns tuple `(3, 3)` indicating 3 rows and 3 columns.
   - `df.columns.tolist()`: Extracts list of column headers.

8. SHOW THE OUTPUT:
   Employee DataFrame:
     Employee Department  Salary
   0     John         HR   50000
   1     Sara         IT   75000
   2     Mike    Finance   65000

   DataFrame Shape (rows, cols): (3, 3)
   Column Names               : ['Employee', 'Department', 'Salary']

9. EXPLAIN THE OUTPUT:
   The printed output displays a clean 3x3 table with row labels `0, 1, 2` and column headers `Employee, Department, Salary`.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Print the total number of elements in df using df.size.
    print("Total cells in DataFrame:", df.size)

11. ONE SMALL CHALLENGE:
    Create a DataFrame with 2 columns (`Book`, `Pages`) and 2 rows, then print its index labels.

12. COMMON MISTAKE:
    Confusing a 1D Series with a 2D DataFrame. A Series is 1 column (`df['Salary']`), while a DataFrame is the entire table (`df`).

13. ONE INTERVIEW QUESTION:
    Question: How are Series and DataFrames related in Pandas?
    Answer: A DataFrame is a container for multiple Series objects, where each column in a DataFrame is an individual Pandas Series sharing a common row index.

14. SUMMARY:
   A DataFrame is a 2D labeled tabular structure containing multiple Series columns sharing a common row index.
"""

r"""
===============================================================================
PANDAS COMPLETE JOURNEY: 01_Introduction.py
===============================================================================
Lesson 1: Introduction to Pandas & Data Analysis Engine
===============================================================================

1. TOPIC NAME:
   Introduction to Pandas & DataFrames

2. SIMPLE EXPLANATION:
   Pandas is a popular Python library designed for data manipulation and analysis. 
   It provides powerful data structures like Series (1D) and DataFrames (2D) 
   that let us load, clean, transform, analyze, and export tabular data easily.

3. WHY DO WE USE IT?
   Raw Python lists and dictionaries become clumsy when working with thousands 
   of rows of structured data. Pandas handles tabular datasets with headers, row labels, 
   missing data, and mixed data types seamlessly in memory.

4. REAL-LIFE EXAMPLE:
   Imagine a digital Microsoft Excel spreadsheet inside your Python program. 
   Pandas lets you open, filter, sort, and calculate summaries across millions of rows 
   with single-line commands.

5. SYNTAX:
   import pandas as pd
   df = pd.DataFrame(data)

6. ONE EASY PROGRAM:
"""

import pandas as pd

# Creating a simple dataset using a dictionary
student_data = {
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Age': [20, 22, 21],
    'Score': [85, 92, 78]
}

# Converting dictionary into a Pandas DataFrame
df = pd.DataFrame(student_data)

print("Pandas Version:", pd.__version__)
print("\nMy First Pandas DataFrame:\n", df)

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `import pandas as pd`: Imports the Pandas library and aliases it as `pd`.
   - `student_data = {...}`: Creates a Python dictionary where keys are column names and values are lists of data.
   - `df = pd.DataFrame(student_data)`: Converts the dictionary into a 2D Pandas DataFrame table.
   - `print(...)`: Displays the Pandas version and the formatted table.

8. SHOW THE OUTPUT:
   Pandas Version: 2.2.3

   My First Pandas DataFrame:
           Name  Age  Score
   0      Alice   20     85
   1        Bob   22     92
   2    Charlie   21     78

9. EXPLAIN THE OUTPUT:
   The printed DataFrame shows 3 columns (`Name`, `Age`, `Score`) and automatically created 
   row numbers on the far left (`0`, `1`, `2`) called the Index.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Create a DataFrame for 2 products with 'Product' and 'Price'.
    products = {'Product': ['Laptop', 'Phone'], 'Price': [1000, 500]}
    df_practice = pd.DataFrame(products)
    print("Practice DataFrame:\n", df_practice)

11. ONE SMALL CHALLENGE:
    Create a DataFrame containing 3 city names and their population values, then print it.

12. COMMON MISTAKE:
    Forgetting to pass equal-length lists in dictionary values when creating a DataFrame (`ValueError: All arrays must be of the same length`).

13. ONE INTERVIEW QUESTION:
    Question: What are the two core data structures in Pandas?
    Answer: Pandas Series (1D labeled array) and Pandas DataFrame (2D labeled tabular data structure).

14. SUMMARY:
   Pandas provides the DataFrame structure to manipulate tabular datasets in Python with high performance.
"""

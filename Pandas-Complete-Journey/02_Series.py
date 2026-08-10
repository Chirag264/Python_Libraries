r"""
===============================================================================
PANDAS COMPLETE JOURNEY: 02_Series.py
===============================================================================
Lesson 2: Understanding Pandas Series (1D Labeled Data)
===============================================================================

1. TOPIC NAME:
   Pandas Series (1D Labeled Array)

2. SIMPLE EXPLANATION:
   A Pandas Series is a 1-dimensional array that can hold any data type 
   (integers, floats, strings). Unlike a basic Python list, every element in a Series 
   has an explicit index label associated with it.

3. WHY DO WE USE IT?
   A Series acts like a single column in an Excel sheet. 
   Custom index labels allow us to lookup values using names instead of positional numbers.

4. REAL-LIFE EXAMPLE:
   A student report card where subjects are row labels and grades are values:
   `Math: 90`, `Science: 85`, `English: 92`.

5. SYNTAX:
   s = pd.Series(data, index=labels)

6. ONE EASY PROGRAM:
"""

import pandas as pd

# Creating a Series with default numeric index
scores = pd.Series([85, 92, 78])
print("Standard Series:\n", scores)

# Creating a Series with custom text index labels
marks = pd.Series([85, 92, 78], index=['Math', 'Science', 'English'])
print("\nCustom Labeled Series:\n", marks)
print("Mark in Science:", marks['Science'])

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `scores = pd.Series([85, 92, 78])`: Creates a 1D Series with default row index `0, 1, 2`.
   - `marks = pd.Series(..., index=['Math', 'Science', 'English'])`: Assigns explicit subject names as index labels.
   - `marks['Science']`: Accesses value `92` using label lookup `'Science'`.

8. SHOW THE OUTPUT:
   Standard Series:
   0    85
   1    92
   2    78
   dtype: int64

   Custom Labeled Series:
   Math       85
   Science    92
   English    78
   dtype: int64
   Mark in Science: 92

9. EXPLAIN THE OUTPUT:
   The output displays index labels on the left and values on the right, followed by data type (`int64`).

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Create a Series of city temperatures with city names as index.
    city_temps = pd.Series([30, 25, 35], index=['Delhi', 'London', 'Dubai'])
    print("City Temps:\n", city_temps)

11. ONE SMALL CHALLENGE:
    Create a Series of 3 items with custom index `['a', 'b', 'c']` and retrieve value at label `'b'`.

12. COMMON MISTAKE:
    Passing index labels whose length does not match the data length (`ValueError: Length of passed values is X, index implies Y`).

13. ONE INTERVIEW QUESTION:
    Question: How is a Pandas Series different from a 1D NumPy array?
    Answer: A Pandas Series has explicit, customizable index labels (strings, dates, integers), while a NumPy array only has zero-based integer positional indices.

14. SUMMARY:
   A Series is a 1D labeled array providing label-based indexing capabilities.
"""

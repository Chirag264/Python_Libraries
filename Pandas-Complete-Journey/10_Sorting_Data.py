r"""
===============================================================================
PANDAS COMPLETE JOURNEY: 10_Sorting_Data.py
===============================================================================
Lesson 10: Sorting Data (sort_values, sort_index, Multi-Column Sorting)
===============================================================================

1. TOPIC NAME:
   Sorting Data (`sort_values()`, `sort_index()`, `ascending`)

2. SIMPLE EXPLANATION:
   Sorting rearranges rows in a DataFrame into alphabetical or numerical order based on 
   one or more columns. `df.sort_values(by='col')` sorts by values in a column, while 
   `df.sort_index()` sorts by row index labels.

3. WHY DO WE USE IT?
   Sorting helps us quickly find the highest sales, lowest prices, top student grades, 
   or arrange names alphabetically.

4. REAL-LIFE EXAMPLE:
   Sorting an online product list by "Price: Low to High" or "Customer Rating: High to Low".

5. SYNTAX:
   df.sort_values(by='col_name', ascending=True)
   df.sort_values(by=['col1', 'col2'], ascending=[True, False])
   df.sort_index()

6. ONE EASY PROGRAM:
"""

import pandas as pd

# Student Marks Dataset
data = {
    'Name': ['Charlie', 'Alice', 'Bob', 'David'],
    'Score': [78, 95, 85, 95],
    'Age': [22, 20, 21, 19]
}
df = pd.DataFrame(data)

print("Original DataFrame:\n", df)

# 1. Sort by Score descending (High to Low)
sorted_score = df.sort_values(by='Score', ascending=False)
print("\n1. Sorted by Score (Highest First):\n", sorted_score)

# 2. Multi-column Sort: Primary by Score (Desc), Secondary by Age (Asc)
sorted_multi = df.sort_values(by=['Score', 'Age'], ascending=[False, True])
print("\n2. Sorted by Score (Desc) then Age (Asc):\n", sorted_multi)

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `df.sort_values(by='Score', ascending=False)`: Sorts rows based on values in column `'Score'` in descending order (highest score first).
   - `df.sort_values(by=['Score', 'Age'], ascending=[False, True])`: Breaks ties in `'Score'` by sorting `'Age'` in ascending order.

8. SHOW THE OUTPUT:
   Original DataFrame:
         Name  Score  Age
   0  Charlie     78   22
   1    Alice     95   20
   2      Bob     85   21
   3    David     95   19

   1. Sorted by Score (Highest First):
         Name  Score  Age
   1    Alice     95   20
   3    David     95   19
   2      Bob     85   21
   0  Charlie     78   22

   2. Sorted by Score (Desc) then Age (Asc):
         Name  Score  Age
   3    David     95   19
   1    Alice     95   20
   2      Bob     85   21
   0  Charlie     78   22

9. EXPLAIN THE OUTPUT:
   In output 1, Alice and David tie at 95. In output 2, David (19) appears before Alice (20) because secondary sort by Age is ascending.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Sort DataFrame by Name alphabetically (Ascending).
    sorted_names = df.sort_values(by='Name')
    print("Alphabetical Order:\n", sorted_names)

11. ONE SMALL CHALLENGE:
    Use `df.sort_index(ascending=False)` to sort rows by their index numbers in reverse order.

12. COMMON MISTAKE:
    Expecting `df.sort_values()` to modify the original DataFrame without setting `inplace=True` or reassigning `df = df.sort_values()`.

13. ONE INTERVIEW QUESTION:
    Question: How do you sort a DataFrame in-place without returning a copy?
    Answer: By setting `inplace=True`, for example: `df.sort_values(by='Salary', inplace=True)`.

14. SUMMARY:
   `sort_values()` and `sort_index()` sort DataFrames across single or multiple columns in ascending or descending order.
"""

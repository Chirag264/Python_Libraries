r"""
===============================================================================
PANDAS COMPLETE JOURNEY: 22_Apply_Function.py
===============================================================================
Lesson 22: Applying Custom Functions (.apply and map)
===============================================================================

1. TOPIC NAME:
   Applying Custom Functions (`df['Col'].apply()`, `df.apply(axis=1)`, `.map()`)

2. SIMPLE EXPLANATION:
   `.apply()` allows us to pass a custom Python function or lambda function across 
   every element in a column or row by row. 
   `.map()` is used to map dictionary values or single Series elements directly.

3. WHY DO WE USE IT?
   When built-in Pandas functions are not enough, `.apply()` gives complete freedom 
   to write custom transformation logic (like complex tax rules or score-to-grade mappings).

4. REAL-LIFE EXAMPLE:
   Applying a grading scale function (`score >= 90 -> 'A'`, `score >= 75 -> 'B'`) across a column of student marks.

5. SYNTAX:
   df['Col'].apply(custom_function)
   df['Col'].apply(lambda x: expression)
   df.apply(function, axis=1)

6. ONE EASY PROGRAM:
"""

import pandas as pd

# Student Scores Dataset
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David'],
    'Score': [92, 65, 88, 45]
}
df = pd.DataFrame(data)

# Custom function to assign letter grades
def assign_grade(score):
    if score >= 90:
        return 'Grade A'
    elif score >= 75:
        return 'Grade B'
    elif score >= 60:
        return 'Grade C'
    else:
        return 'Grade F'

# 1. Applying custom function to 'Score' column
df['Grade'] = df['Score'].apply(assign_grade)

# 2. Applying lambda function to double scores
df['Double_Score'] = df['Score'].apply(lambda x: x * 2)

print("DataFrame after .apply():\n", df)

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `def assign_grade(score)`: Defines a custom function that takes a number and returns a grade string.
   - `df['Score'].apply(assign_grade)`: Passes each value in `'Score'` to `assign_grade()` and stores results in column `'Grade'`.
   - `df['Score'].apply(lambda x: x * 2)`: Uses an inline lambda function to double each score.

8. SHOW THE OUTPUT:
   DataFrame after .apply():
          Name  Score    Grade  Double_Score
   0     Alice     92  Grade A           184
   1       Bob     65  Grade C           130
   2   Charlie     88  Grade B           176
   3     David     45  Grade F            90

9. EXPLAIN THE OUTPUT:
   Scores 92, 65, 88, and 45 were mapped to Grade A, Grade C, Grade B, and Grade F respectively. Double_Score holds 2x score values.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Map binary codes using .map({'Pass': 1, 'Fail': 0}).
    df_practice = pd.DataFrame({'Result': ['Pass', 'Fail', 'Pass']})
    df_practice['Binary'] = df_practice['Result'].map({'Pass': 1, 'Fail': 0})
    print("Mapped Result:\n", df_practice)

11. ONE SMALL CHALLENGE:
    Use `df.apply(axis=1)` to create a column 'Summary' combining Name and Score into string `"Alice scored 92"`.

12. COMMON MISTAKE:
    Using `.apply()` for simple vectorized arithmetic like `df['Score'].apply(lambda x: x + 5)` instead of fast native Pandas math `df['Score'] + 5`.

13. ONE INTERVIEW QUESTION:
    Question: What is the difference between `.apply()` and `.map()` in Pandas?
    Answer: `.map()` is a Series method used for element-wise dictionary mapping or function mapping. `.apply()` operates on both Series and DataFrames and supports multi-column row-wise operations (`axis=1`).

14. SUMMARY:
   `.apply()` passes custom Python functions across Series columns or DataFrame rows (`axis=1`).
"""

r"""
===============================================================================
PANDAS COMPLETE JOURNEY: 14_Missing_Values.py
===============================================================================
Lesson 14: Handling Missing Data (isna, dropna, fillna)
===============================================================================

1. TOPIC NAME:
   Handling Missing Data (`isna()`, `dropna()`, `fillna()`)

2. SIMPLE EXPLANATION:
   Real datasets often have missing entries, represented in Pandas as `NaN` (Not a Number) or `None`. 
   Pandas provides three key functions:
   - `df.isna()`: Detects missing values (returns True/False).
   - `df.dropna()`: Deletes rows containing missing values.
   - `df.fillna(value)`: Replaces missing values with a default number or text.

3. WHY DO WE USE IT?
   Machine learning algorithms cannot handle `NaN` values and will throw runtime errors 
   if missing data is not cleaned first.

4. REAL-LIFE EXAMPLE:
   Filling blank customer age fields with the average customer age in a survey.

5. SYNTAX:
   df.isna().sum()
   df.dropna(subset=['Col'])
   df['Col'].fillna(value)

6. ONE EASY PROGRAM:
"""

import pandas as pd
import numpy as np

# Sample Dataset with missing values (NaN)
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David'],
    'Age': [25, np.nan, 30, np.nan],
    'Salary': [50000, 60000, np.nan, 80000]
}
df = pd.DataFrame(data)

print("Original Dataset with NaNs:\n", df)

# 1. Count missing values per column
print("\n1. Missing Values Count:\n", df.isna().sum())

# 2. Fill missing 'Age' values with the mean age
mean_age = df['Age'].mean()
df['Age_Filled'] = df['Age'].fillna(mean_age)

# 3. Drop rows where 'Salary' is missing
df_clean = df.dropna(subset=['Salary'])

print("\nDataset After Filling Age & Dropping Missing Salary:\n", df_clean)

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `df.isna().sum()`: Sums boolean True values per column to count missing entries.
   - `df['Age'].mean()`: Computes average of non-null ages `(25 + 30) / 2 = 27.5`.
   - `df['Age'].fillna(mean_age)`: Replaces `NaN` entries in `Age` with `27.5`.
   - `df.dropna(subset=['Salary'])`: Drops row 2 because its `Salary` is `NaN`.

8. SHOW THE OUTPUT:
   Original Dataset with NaNs:
         Name   Age   Salary
   0    Alice  25.0  50000.0
   1      Bob   NaN  60000.0
   2  Charlie  30.0      NaN
   3    David   NaN  80000.0

   1. Missing Values Count:
   Name      0
   Age       2
   Salary    1
   dtype: int64

   Dataset After Filling Age & Dropping Missing Salary:
       Name   Age   Salary  Age_Filled
   0  Alice  25.0  50000.0        25.0
   1    Bob   NaN  60000.0        27.5
   3  David   NaN  80000.0        27.5

9. EXPLAIN THE OUTPUT:
   `isna().sum()` identified 2 missing ages and 1 missing salary. `fillna` replaced missing ages with 27.5, and `dropna` removed Charlie (whose salary was NaN).

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Fill all missing values in entire DataFrame with 0.
    df_zero = df.fillna(0)
    print("Filled with Zero:\n", df_zero)

11. ONE SMALL CHALLENGE:
    Drop any row from `df` that has 2 or more missing values using `df.dropna(thresh=2)`.

12. COMMON MISTAKE:
    Trying to compare `NaN` values directly using `df['Age'] == np.nan`. In Python, `NaN != NaN` is always True! Always use `df['Age'].isna()`.

13. ONE INTERVIEW QUESTION:
    Question: What is the difference between `dropna()` and `fillna()`?
    Answer: `dropna()` removes entire rows or columns containing `NaN` values, whereas `fillna()` keeps the row structure intact and replaces `NaN` entries with a specified scalar value, mean, or median.

14. SUMMARY:
   Missing data (`NaN`) is detected with `isna()`, removed with `dropna()`, or imputed with `fillna()`.
"""

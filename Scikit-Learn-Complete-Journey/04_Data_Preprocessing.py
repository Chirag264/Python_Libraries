r"""
===============================================================================
SCIKIT-LEARN COMPLETE JOURNEY: 04_Data_Preprocessing.py
===============================================================================
Lesson 4: Handling Missing Values with SimpleImputer
===============================================================================

1. TOPIC NAME:
   Imputing Missing Data (`SimpleImputer`, `strategy='mean'|'median'|'most_frequent'`)

2. SIMPLE EXPLANATION:
   Real datasets often contain missing entries, loaded in Python as `NaN` (Not a Number). 
   Scikit-Learn's `SimpleImputer` handles this by replacing `NaN` values with a calculated 
   estimate, such as the column average (`mean`), middle value (`median`), or most common label (`most_frequent`).

3. WHY DO WE USE IT?
   Most Scikit-Learn models cannot handle datasets containing `NaN` values and will crash 
   during training if missing values are not filled.

4. REAL-LIFE EXAMPLE:
   An interviewer filling in missing feedback ratings on a candidate's scorecard with the company's average score.

5. SYNTAX:
   from sklearn.impute import SimpleImputer
   imputer = SimpleImputer(strategy='mean')
   X_imputed = imputer.fit_transform(X)

6. ONE EASY PROGRAM:
"""

import numpy as np
from sklearn.impute import SimpleImputer

# Synthetic dataset with missing values (np.nan)
# 4 samples, 2 numerical features
X = np.array([
    [10, 100],
    [np.nan, 200],
    [30, np.nan],
    [40, 400]
])

print("Original Features Matrix with NaNs:\n", X)

# 1. Instantiate the SimpleImputer with median strategy
imputer = SimpleImputer(strategy='median')

# 2. Fit imputer and transform dataset (fit computes median, transform replaces NaNs)
X_clean = imputer.fit_transform(X)

print("\n--- Imputed Features Matrix ---")
print(X_clean)

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `SimpleImputer(strategy='median')`: Configures the imputer to fill NaNs using column median values.
   - `fit_transform(X)`: Calculates column medians (Col1 median = 30.0, Col2 median = 200.0) and replaces NaNs.

8. SHOW THE OUTPUT:
   Original Features Matrix with NaNs:
    [[ 10. 100.]
    [ nan 200.]
    [ 30.  nan]
    [ 40. 400.]]

   --- Imputed Features Matrix ---
   [[ 10. 100.]
    [ 30. 200.]
    [ 30. 200.]
    [ 40. 400.]]

9. EXPLAIN THE OUTPUT:
   The `NaN` in column 1 was replaced with the median 30.0, and the `NaN` in column 2 was replaced with 200.0.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Impute using strategy='mean' (average).
    mean_imputer = SimpleImputer(strategy='mean')
    print("Mean Imputed Matrix:\n", mean_imputer.fit_transform(X))

11. ONE SMALL CHALLENGE:
    Impute a string categorical column containing `NaN` using `strategy='most_frequent'`.

12. COMMON MISTAKE:
    Fitting the imputer on test data. Always fit the imputer on training data only (`imputer.fit(X_train)`), then transform both train and test sets using `imputer.transform()`.

13. ONE INTERVIEW QUESTION:
    Question: Why shouldn't you call `fit_transform()` on the test dataset?
    Answer: Calling `fit_transform()` on the test dataset causes data leakage, as it calculates test metrics (like mean/median) which leak information from the test evaluation set into the model.

14. SUMMARY:
   `SimpleImputer` replaces missing values (`NaN`) in features using strategies like `mean` or `median`.
"""

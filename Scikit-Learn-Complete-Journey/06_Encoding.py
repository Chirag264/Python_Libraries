r"""
===============================================================================
SCIKIT-LEARN COMPLETE JOURNEY: 06_Encoding.py
===============================================================================
Lesson 6: Categorical Encoding (OneHotEncoder & OrdinalEncoder)
===============================================================================

1. TOPIC NAME:
   Categorical Encoding (`OneHotEncoder`, `OrdinalEncoder`)

2. SIMPLE EXPLANATION:
   Machine learning algorithms only understand numbers. 
   Categorical encoding converts text columns (like `'City'` or `'Education'`) into numbers:
   - `OrdinalEncoder`: Maps categories with a natural order to ascending integers (e.g. `'Low' -> 0`, `'Medium' -> 1`, `'High' -> 2`).
   - `OneHotEncoder`: Maps categories with no order to separate binary dummy columns (`0` or `1`).

3. WHY DO WE USE IT?
   To represent non-numeric nominal features (Gender, Color, Country) or ordinal features 
   (Ratings, Grades) as numerical inputs for mathematical ML models.

4. REAL-LIFE EXAMPLE:
   Assigning ID numbers to different countries: France (1, 0, 0), Germany (0, 1, 0), Spain (0, 0, 1).

5. SYNTAX:
   from sklearn.preprocessing import OneHotEncoder, OrdinalEncoder
   encoder = OneHotEncoder(sparse_output=False, drop='first')
   encoded_matrix = encoder.fit_transform(df[['Category']])

6. ONE EASY PROGRAM:
"""

import pandas as pd
import numpy as np
from sklearn.preprocessing import OneHotEncoder, OrdinalEncoder

# Sample Categorical Dataset
df = pd.DataFrame({
    'City': ['Paris', 'London', 'Paris', 'Berlin'],
    'Size': ['Medium', 'Small', 'Large', 'Medium']
})

print("Original DataFrame:\n", df)

# 1. Ordinal Encoding for ordered categorical column 'Size'
size_order = [['Small', 'Medium', 'Large']]
ord_enc = OrdinalEncoder(categories=size_order)
df['Size_Encoded'] = ord_enc.fit_transform(df[['Size']])

# 2. One-Hot Encoding for unordered categorical column 'City'
# sparse_output=False returns a dense numpy array
ohe = OneHotEncoder(sparse_output=False)
city_ohe = ohe.fit_transform(df[['City']])
city_ohe_df = pd.DataFrame(city_ohe, columns=ohe.get_feature_names_out(['City']))

print("\n--- Ordinal Encoded Size column ---")
print(df[['Size', 'Size_Encoded']])

print("\n--- One-Hot Encoded City columns ---")
print(city_ohe_df)

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `OrdinalEncoder(categories=size_order)`: Configures ordinal scale values (Small -> 0.0, Medium -> 1.0, Large -> 2.0).
   - `OneHotEncoder(sparse_output=False)`: Creates binary dummy columns representing `'City_Berlin'`, `'City_London'`, and `'City_Paris'`.

8. SHOW THE OUTPUT:
   Original DataFrame:
        City    Size
   0   Paris  Medium
   1  London   Small
   2   Paris   Large
   3  Berlin  Medium

   --- Ordinal Encoded Size column ---
        Size  Size_Encoded
   0  Medium           1.0
   1   Small           0.0
   2   Large           2.0
   3  Medium           1.0

   --- One-Hot Encoded City columns ---
      City_Berlin  City_London  City_Paris
   0          0.0          0.0         1.0
   1          0.0          1.0         0.0
   2          0.0          0.0         1.0
   3          1.0          0.0         0.0

9. EXPLAIN THE OUTPUT:
   `Size` column was mapped to `0.0`, `1.0`, or `2.0`. `City` column was expanded into 3 distinct binary columns representing cities.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: One-hot encode using drop='first' to prevent multicollinearity.
    ohe_drop = OneHotEncoder(sparse_output=False, drop='first')
    print("OHE with Drop First:\n", ohe_drop.fit_transform(df[['City']]))

11. ONE SMALL CHALLENGE:
    Label encode the target vector `y` using `LabelEncoder`.

12. COMMON MISTAKE:
    One-hot encoding columns with extremely high cardinality (like User ZIP codes), which generates thousands of sparse columns and causes memory overload.

13. ONE INTERVIEW QUESTION:
    Question: Why do we often set `drop='first'` in `OneHotEncoder`?
    Answer: Setting `drop='first'` drops the first dummy column to prevent multicollinearity (the dummy variable trap), as the dropped column's state can be perfectly inferred from the remaining columns.

14. SUMMARY:
   `OrdinalEncoder` maps ordered categorical columns to integers, while `OneHotEncoder` converts unordered categories into binary columns.
"""

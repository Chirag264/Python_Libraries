r"""
===============================================================================
SCIKIT-LEARN COMPLETE JOURNEY: 05_Feature_Scaling.py
===============================================================================
Lesson 5: Scaling Features with StandardScaler & MinMaxScaler
===============================================================================

1. TOPIC NAME:
   Feature Scaling (`StandardScaler`, `MinMaxScaler`)

2. SIMPLE EXPLANATION:
   Numerical features in raw datasets often have widely different ranges (e.g., Age 0-100 vs Annual Salary $0-200,000). 
   - `StandardScaler` (Standardization): Scales features to have mean = 0 and variance = 1 (z-score scaling).
   - `MinMaxScaler` (Normalization): Compresses features into a fixed range of [0, 1].

3. WHY DO WE USE IT?
   Algorithms based on distance (like KNN, K-Means, SVM) or gradient descent (like Logistic Regression) 
   will treat larger-scale features (Salary) as far more important than smaller-scale features (Age) if they aren't scaled first.

4. REAL-LIFE EXAMPLE:
   Converting multiple currencies (USD, Euros, Yen) to a single base currency before comparing prices.

5. SYNTAX:
   from sklearn.preprocessing import StandardScaler, MinMaxScaler
   scaler = StandardScaler()
   X_scaled = scaler.fit_transform(X)

6. ONE EASY PROGRAM:
"""

import numpy as np
from sklearn.preprocessing import StandardScaler, MinMaxScaler

# Dataset: Customer age (0-100) vs Salary (in thousands)
X = np.array([
    [20, 20.0],
    [30, 40.0],
    [40, 60.0],
    [50, 80.0]
])

print("Original Data (Age vs Salary):\n", X)

# 1. Standardization (StandardScaler: mean=0, std=1)
std_scaler = StandardScaler()
X_std = std_scaler.fit_transform(X)

# 2. Normalization (MinMaxScaler: range 0 to 1)
minmax_scaler = MinMaxScaler()
X_minmax = minmax_scaler.fit_transform(X)

print("\n--- Standardized Data (StandardScaler) ---")
print(np.round(X_std, 2))

print("\n--- Normalized Data (MinMaxScaler) ---")
print(np.round(X_minmax, 2))

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `StandardScaler()`: Initializes standard z-score scaling.
   - `MinMaxScaler()`: Initializes min-max scaling mapping all values to `[0, 1]`.
   - `fit_transform(X)`: Scales both features in X based on their column statistics.

8. SHOW THE OUTPUT:
   Original Data (Age vs Salary):
    [[20. 20.]
    [30. 40.]
    [40. 60.]
    [50. 80.]]

   --- Standardized Data (StandardScaler) ---
   [[-1.34 -1.34]
    [-0.45 -0.45]
    [ 0.45  0.45]
    [ 1.34  1.34]]

   --- Normalized Data (MinMaxScaler) ---
   [[0.   0.  ]
    [0.33 0.33]
    [0.67 0.67]
    [1.   1.  ]]

9. EXPLAIN THE OUTPUT:
   `StandardScaler` centered the variables at mean 0 with standard deviation 1. `MinMaxScaler` mapped the smallest values (20, 20.0) to 0.0, and the largest values (50, 80.0) to 1.0.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Print mean and variance of standardized features.
    print("Means:", np.round(X_std.mean(axis=0), 2))
    print("Variance:", np.round(X_std.var(axis=0), 2))

11. ONE SMALL CHALLENGE:
    Compare the resilience of `StandardScaler` and `MinMaxScaler` to outliers.

12. COMMON MISTAKE:
    Fitting the scaler on the testing dataset. Always fit on training data only (`scaler.fit(X_train)`), and then transform both (`X_train_scaled = scaler.transform(X_train)` and `X_test_scaled = scaler.transform(X_test)`).

13. ONE INTERVIEW QUESTION:
    Question: When should you prefer `StandardScaler` over `MinMaxScaler`?
    Answer: Prefer `StandardScaler` when features contain outliers, as `MinMaxScaler` will compress normal data into a tiny range to accommodate extreme outliers, whereas `StandardScaler` is more robust.

14. SUMMARY:
   `StandardScaler` standardizes data to mean 0 and std 1, while `MinMaxScaler` normalizes features to the range `[0, 1]`.
"""

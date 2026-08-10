r"""
===============================================================================
SCIKIT-LEARN COMPLETE JOURNEY: 01_Introduction.py
===============================================================================
Lesson 1: Introduction to Scikit-Learn & Estimator API Design
===============================================================================

1. TOPIC NAME:
   Introduction to Scikit-Learn & the Estimator API (`fit()`, `predict()`, `transform()`)

2. SIMPLE EXPLANATION:
   Scikit-Learn (`sklearn`) is Python's premier classic Machine Learning library. 
   It uses a uniform, clean interface style called the **Estimator API**. 
   All algorithms in Scikit-Learn are implemented as classes that share the same three key methods:
   - `fit(X, y)`: Trains/fits the model on data.
   - `predict(X)`: Makes predictions on new data.
   - `transform(X)`: Transforms features (used in preprocessing/scaling).

3. WHY DO WE USE IT?
   The unified API design means once you learn how to train one model (like Linear Regression), 
   you know how to train any other model (like Random Forest or SVM) with the exact same code pattern.

4. REAL-LIFE EXAMPLE:
   Think of the Estimator API as a standard wall socket outlet. No matter if you plug in 
   a microwave, a lamp, or a laptop, they all use the same plug connector.

5. SYNTAX:
   from sklearn.linear_model import LinearRegression
   model = LinearRegression()
   model.fit(X_train, y_train)
   predictions = model.predict(X_test)

6. ONE EASY PROGRAM:
"""

import numpy as np
from sklearn.linear_model import LinearRegression

# Synthetic X (hours studied) and y (marks scored)
# Scikit-learn expects 2D array for X (samples, features) and 1D array for y
X = np.array([[1], [2], [3], [4], [5]])
y = np.array([50, 60, 70, 80, 90])

# 1. Instantiate the Estimator model
model = LinearRegression()

# 2. Fit/Train the model on data
model.fit(X, y)

# 3. Predict output for new input (e.g. 6 hours of studying)
new_input = np.array([[6]])
prediction = model.predict(new_input)

print("Scikit-Learn LinearRegression trained successfully!")
print(f"Prediction for 6 hours of study: {prediction[0]:.1f} marks")

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `model = LinearRegression()`: Initializes the linear regression estimator object.
   - `model.fit(X, y)`: Fits the regression line to the input coordinates.
   - `model.predict([[6]])`: Passes 6 hours of study to predict corresponding mark output.

8. SHOW THE OUTPUT:
   Scikit-Learn LinearRegression trained successfully!
   Prediction for 6 hours of study: 100.0 marks

9. EXPLAIN THE OUTPUT:
   The model learned the mapping `y = 10 * X + 40` and predicted exactly 100.0 marks for 6 study hours.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Predict marks for 8 hours of studying.
    pred_8 = model.predict(np.array([[8]]))
    print("Prediction for 8 hours:", pred_8[0])

11. ONE SMALL CHALLENGE:
    Create a new instance of `LinearRegression` and fit it on points `X = [[10], [20]]`, `y = [100, 200]`.

12. COMMON MISTAKE:
    Passing a 1D array to `fit()` as feature matrix `X`. Scikit-Learn always expects `X` to be a 2D array-like structure `(n_samples, n_features)`.

13. ONE INTERVIEW QUESTION:
    Question: What is the difference between `fit()`, `transform()`, and `fit_transform()` in Scikit-Learn?
    Answer: `fit()` calculates parameters (e.g. mean/std of scaler); `transform()` applies those parameters to scale the dataset; `fit_transform()` does both steps sequentially in a single fast execution.

14. SUMMARY:
   Scikit-Learn uses a uniform Estimator API interface (`fit`, `predict`, `transform`) across all algorithms.
"""

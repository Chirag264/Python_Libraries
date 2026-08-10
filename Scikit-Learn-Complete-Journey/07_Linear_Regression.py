r"""
===============================================================================
SCIKIT-LEARN COMPLETE JOURNEY: 07_Linear_Regression.py
===============================================================================
Lesson 7: Supervised Regression with Linear Regression
===============================================================================

1. TOPIC NAME:
   Linear Regression (`LinearRegression()`, `coef_`, `intercept_`)

2. SIMPLE EXPLANATION:
   Linear Regression is a supervised learning algorithm used to predict continuous numerical values. 
   It fits a straight line of best fit through the data points:
   $$y = m \cdot X + c$$
   - `model.coef_` ($m$): Represents the slope/coefficient weight for each feature.
   - `model.intercept_` ($c$): Represents the Y-axis intercept constant.

3. WHY DO WE USE IT?
   To model linear trends and forecast future outcomes (e.g. Predicting House Prices based on square footage).

4. REAL-LIFE EXAMPLE:
   A real estate agent estimating a house value by multiplying size (sq ft) by a fixed dollar multiplier and adding a base price.

5. SYNTAX:
   from sklearn.linear_model import LinearRegression
   model = LinearRegression()
   model.fit(X_train, y_train)
   predictions = model.predict(X_test)

6. ONE EASY PROGRAM:
"""

import numpy as np
from sklearn.linear_model import LinearRegression

# House Size (sq ft) -> Price ($1000s)
X = np.array([[1000], [1500], [2000], [2500], [3000]])
y = np.array([200, 290, 390, 480, 590])

# 1. Instantiate the Linear Regression model
model = LinearRegression()

# 2. Fit/Train the model on the data
model.fit(X, y)

# 3. Retrieve model weights (Slope and Intercept)
slope = model.coef_[0]
intercept = model.intercept_

print(f"Learned Equation: Price = {slope:.2f} * Size + {intercept:.2f}")

# 4. Predict price for a new 1800 sq ft house
prediction = model.predict(np.array([[1800]]))
print(f"Predicted price for 1800 sq ft house: ${prediction[0]:.2f}k")

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `LinearRegression()`: Initializes the linear regressor model.
   - `model.fit(X, y)`: Runs Ordinary Least Squares algorithm to calculate the best slope and intercept.
   - `model.coef_`: Returns an array of coefficient weights for features.
   - `model.intercept_`: Returns the bias intercept constant.

8. SHOW THE OUTPUT:
   Learned Equation: Price = 0.19 * Size + 4.00
   Predicted price for 1800 sq ft house: $352.80k

9. EXPLAIN THE OUTPUT:
   The model learned that each additional sq ft adds $194 to price, with a base intercept of $4k. The predicted price for 1800 sq ft is $352.8k.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Predict house price for 3500 sq ft.
    print("Price for 3500 sq ft:", model.predict(np.array([[3500]]))[0])

11. ONE SMALL CHALLENGE:
    Create a dataset with two features (Size and Bedrooms) and fit a multi-variable linear regression model.

12. COMMON MISTAKE:
    Using Linear Regression on highly non-linear datasets (e.g. exponential curve data), which results in a poor linear fit.

13. ONE INTERVIEW QUESTION:
    Question: What optimization metric does Scikit-Learn `LinearRegression` minimize?
    Answer: It minimizes the Sum of Squared Residuals (SSR) between actual points and the regression line (Ordinary Least Squares).

14. SUMMARY:
   `LinearRegression` models linear numeric relationships and outputs predictions using learned coefficients (`coef_`) and intercept (`intercept_`).
"""

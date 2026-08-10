r"""
===============================================================================
SCIKIT-LEARN COMPLETE JOURNEY: 08_Logistic_Regression.py
===============================================================================
Lesson 8: Supervised Binary Classification with Logistic Regression
===============================================================================

1. TOPIC NAME:
   Logistic Regression (`LogisticRegression()`, `predict_proba()`)

2. SIMPLE EXPLANATION:
   Logistic Regression is a supervised learning algorithm used for binary classification 
   (predicting categories like Yes/No, Spam/Not Spam, Pass/Fail). 
   It fits a sigmoid S-curve that outputs probability scores between 0 and 1:
   - Values $\ge 0.5$ are classified as class `1`.
   - Values $< 0.5$ are classified as class `0`.

3. WHY DO WE USE IT?
   To estimate target classification probabilities (e.g. Risk probability of customer churn).

4. REAL-LIFE EXAMPLE:
   An email filter scoring incoming emails: probability > 90% spam -> moves to spam folder.

5. SYNTAX:
   from sklearn.linear_model import LogisticRegression
   model = LogisticRegression()
   model.fit(X_train, y_train)
   probabilities = model.predict_proba(X_test)

6. ONE EASY PROGRAM:
"""

import numpy as np
from sklearn.linear_model import LogisticRegression

# Customer Age (X) -> Churn target (y: 1 = Churned, 0 = Stayed)
X = np.array([[20], [25], [30], [45], [50], [60]])
y = np.array([0, 0, 0, 1, 1, 1])

# 1. Instantiate the Logistic Regression model
model = LogisticRegression()

# 2. Fit/Train the model on the data
model.fit(X, y)

# 3. Predict class label for a new customer aged 35
prediction = model.predict(np.array([[35]]))

# 4. Predict probability scores (Stayed vs Churned)
probabilities = model.predict_proba(np.array([[35]]))[0]

print(f"Age 35 Churn Prediction Class: {prediction[0]}")
print(f"Probability of Staying (0)    : {probabilities[0] * 100:.1f}%")
print(f"Probability of Churning (1)   : {probabilities[1] * 100:.1f}%")

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `LogisticRegression()`: Initializes the logistic regression classifier.
   - `model.fit(X, y)`: Fits the logistic S-curve to boundaries separating labels 0 and 1.
   - `model.predict([[35]])`: Returns the binary class output `0` or `1` using a default 0.5 threshold.
   - `model.predict_proba([[35]])`: Returns probability arrays for both classes `[prob_0, prob_1]`.

8. SHOW THE OUTPUT:
   Age 35 Churn Prediction Class: 0
   Probability of Staying (0)    : 66.8%
   Probability of Churning (1)   : 33.2%

9. EXPLAIN THE OUTPUT:
   A customer aged 35 is classified as `0` (Stayed) because the churn probability (33.2%) is below the 50% classification threshold.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Predict churn probability for age 55.
    prob_55 = model.predict_proba(np.array([[55]]))[0]
    print(f"Age 55 Churn Probability: {prob_55[1] * 100:.1f}%")

11. ONE SMALL CHALLENGE:
    Print model intercept and coefficient using `model.intercept_` and `model.coef_`.

12. COMMON MISTAKE:
    Assuming Logistic Regression is a regression model because of the word "Regression" in its name. It is strictly a classification model!

13. ONE INTERVIEW QUESTION:
    Question: How is `predict()` different from `predict_proba()` in Logistic Regression?
    Answer: `predict()` returns the final class label (0 or 1) using a default 0.5 threshold, whereas `predict_proba()` returns continuous probability estimates for each target class.

14. SUMMARY:
   `LogisticRegression` predicts binary category labels and probability scores using a sigmoid S-curve.
"""

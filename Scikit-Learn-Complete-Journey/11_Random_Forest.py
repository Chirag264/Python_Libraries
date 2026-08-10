r"""
===============================================================================
SCIKIT-LEARN COMPLETE JOURNEY: 11_Random_Forest.py
===============================================================================
Lesson 11: Ensemble Classification with Random Forests
===============================================================================

1. TOPIC NAME:
   Random Forests (`RandomForestClassifier()`, `n_estimators`, `feature_importances_`)

2. SIMPLE EXPLANATION:
   A Random Forest is an **ensemble** algorithm that combines multiple individual Decision Trees 
   to make a collective classification prediction. 
   It trains each tree on random subsets of data rows and features (bagging). 
   To predict, it asks all trees for their vote and selects the majority class label.

3. WHY DO WE USE IT?
   Individual decision trees overfit easily. Random Forests average out these individual 
   errors, making the model far more accurate, robust, and stable.

4. REAL-LIFE EXAMPLE:
   Asking a jury of 100 diverse citizens to cast votes on a court verdict instead of 
   relying on a single judge's opinion.

5. SYNTAX:
   from sklearn.ensemble import RandomForestClassifier
   model = RandomForestClassifier(n_estimators=100, max_depth=5, random_state=42)
   model.fit(X, y)

6. ONE EASY PROGRAM:
"""

import numpy as np
from sklearn.ensemble import RandomForestClassifier

# Dataset: Features [Age, Income_k, Debt_k] -> Default Risk (y: 1=High, 0=Low)
X = np.array([
    [25, 50, 10],
    [30, 60, 5],
    [45, 120, 20],
    [50, 140, 0],
    [22, 30, 45],
    [35, 80, 80]
])
y = np.array([0, 0, 0, 0, 1, 1])

# 1. Instantiate the Random Forest model with 10 trees
model = RandomForestClassifier(n_estimators=10, max_depth=3, random_state=42)

# 2. Fit/Train the model
model.fit(X, y)

# 3. Print Feature Importances (which variables were most useful in split decisions)
importances = model.feature_importances_
print("Feature Importances:")
print(f"Age    : {importances[0]*100:.1f}%")
print(f"Income : {importances[1]*100:.1f}%")
print(f"Debt   : {importances[2]*100:.1f}%")

# 4. Predict output for customer: Age=28, Income=45k, Debt=40k
new_cust = np.array([[28, 45, 40]])
prediction = model.predict(new_cust)
print(f"\nPrediction for customer: Class {prediction[0]}")

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `RandomForestClassifier(n_estimators=10)`: Instantiates forest containing 10 decision trees.
   - `model.fit(X, y)`: Fits 10 trees on bootstrap samples of the dataset.
   - `model.feature_importances_`: Computes Gini impurity reductions to score feature importance.

8. SHOW THE OUTPUT:
   Feature Importances:
   Age    : 16.0%
   Income : 28.5%
   Debt   : 55.6%

   Prediction for customer: Class 1

9. EXPLAIN THE OUTPUT:
   The model identified `Debt` as the most critical feature (55.6% importance score). The customer was classified as class 1 (High Default Risk).

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Predict probability scores using model.predict_proba.
    print("Probabilities:", model.predict_proba(new_cust)[0])

11. ONE SMALL CHALLENGE:
    Compare classification accuracy between `n_estimators=10` and `n_estimators=100`.

12. COMMON MISTAKE:
    Expecting trees inside Random Forest to look identical. Each tree is trained on a different random subset of features and rows to maximize forest diversity.

13. ONE INTERVIEW QUESTION:
    Question: What is "Out-Of-Bag" (OOB) error in Random Forest?
    Answer: OOB error is a method of measuring prediction error of a random forest using training samples that were left out of the bootstrap subset for a particular tree, acting as an internal validation set.

14. SUMMARY:
   `RandomForestClassifier` trains an ensemble of diverse decision trees to deliver robust, stable majority-vote predictions.
"""

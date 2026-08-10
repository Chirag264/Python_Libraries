r"""
===============================================================================
SCIKIT-LEARN COMPLETE JOURNEY: 15_Model_Evaluation.py
===============================================================================
Lesson 15: Model Evaluation Metrics (Classification & Regression)
===============================================================================

1. TOPIC NAME:
   Model Evaluation Metrics (`accuracy_score`, `confusion_matrix`, `mean_squared_error`, `r2_score`)

2. SIMPLE EXPLANATION:
   To evaluate how well our trained models perform, we use specific evaluation metrics:
   - **Classification**: `accuracy_score` (fraction of correct predictions), `precision_score`, `recall_score`, and `confusion_matrix` (grid of true vs predicted values).
   - **Regression**: `mean_squared_error` (MSE: average squared difference) and `r2_score` (R-squared: goodness of fit percentage).

3. WHY DO WE USE IT?
   Without standardized metrics, we cannot compare models to decide which one is accurate 
   enough for production release.

4. REAL-LIFE EXAMPLE:
   A teacher grading exam papers using a rubric: checking the total accuracy score (%) and 
   analyzing what types of questions the student got wrong.

5. SYNTAX:
   from sklearn.metrics import accuracy_score, confusion_matrix, mean_squared_error, r2_score
   acc = accuracy_score(y_true, y_pred)
   mse = mean_squared_error(y_true, y_pred)

6. ONE EASY PROGRAM:
"""

from sklearn.metrics import accuracy_score, confusion_matrix, mean_squared_error, r2_score

# --- Part 1: Classification Metrics ---
y_true_cls = [0, 1, 1, 0, 1, 1]
y_pred_cls = [0, 0, 1, 0, 1, 0]  # Missing 2 positive class predictions!

accuracy = accuracy_score(y_true_cls, y_pred_cls)
conf_matrix = confusion_matrix(y_true_cls, y_pred_cls)

print("=== Classification Metrics ===")
print(f"Accuracy Score    : {accuracy * 100:.1f}%")
print("Confusion Matrix  :\n", conf_matrix)

# --- Part 2: Regression Metrics ---
y_true_reg = [100.0, 150.0, 200.0]
y_pred_reg = [105.0, 145.0, 210.0]

mse = mean_squared_error(y_true_reg, y_pred_reg)
r2 = r2_score(y_true_reg, y_pred_reg)

print("\n=== Regression Metrics ===")
print(f"Mean Squared Error (MSE): {mse:.2f}")
print(f"R-squared Score (R2)   : {r2 * 100:.1f}%")

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `accuracy_score(y_true_cls, y_pred_cls)`: Calculates fraction of correct predictions: `4 / 6 = 66.7%`.
   - `confusion_matrix(y_true, y_pred)`: Returns matrix mapping True Negatives (2), False Positives (0), False Negatives (2), and True Positives (2).
   - `mean_squared_error(...)`: Computes average squared errors: `((5)^2 + (-5)^2 + (10)^2) / 3 = 50.0`.
   - `r2_score(...)`: Calculates the percentage of variance explained by model: `94.0%`.

8. SHOW THE OUTPUT:
   === Classification Metrics ===
   Accuracy Score    : 66.7%
   Confusion Matrix  :
    [[2 0]
    [2 2]]

   === Regression Metrics ===
   Mean Squared Error (MSE): 50.00
   R-squared Score (R2)   : 94.0%

9. EXPLAIN THE OUTPUT:
   The classifier achieved 66.7% accuracy with 2 false negatives. The regressor achieved a high R2 score of 94.0% with an MSE of 50.0.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Calculate Root Mean Squared Error (RMSE).
    import numpy as np
    rmse = np.sqrt(mse)
    print("RMSE Score:", round(rmse, 2))

11. ONE SMALL CHALLENGE:
    Compute and print the `classification_report` showing precision, recall, and F1-score.

12. COMMON MISTAKE:
    Using `accuracy_score` on highly imbalanced datasets (e.g. 99% non-fraud, 1% fraud), where a dummy model predicting "no fraud" gets 99% accuracy but fails to catch any fraud. Use Precision, Recall, or F1-score instead!

13. ONE INTERVIEW QUESTION:
    Question: What is the difference between Precision and Recall?
    Answer: Precision is the fraction of predicted positives that are actually positive (minimizes false positives), whereas Recall is the fraction of actual positives that were correctly identified (minimizes false negatives).

14. SUMMARY:
   We evaluate classifiers using accuracy, precision, recall, and confusion matrices, and regressors using MSE and R2 scores.
"""

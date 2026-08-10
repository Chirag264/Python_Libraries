r"""
===============================================================================
SCIKIT-LEARN COMPLETE JOURNEY: 16_Cross_Validation.py
===============================================================================
Lesson 16: K-Fold Cross-Validation (cross_val_score)
===============================================================================

1. TOPIC NAME:
   Cross-Validation (`cross_val_score()`, K-Fold)

2. SIMPLE EXPLANATION:
   Cross-Validation is a robust model evaluation method. 
   Instead of splitting data once, K-Fold cross-validation splits the data into $K$ equal parts (folds). 
   It trains the model $K$ times: each time using a different fold as the test set 
   and the remaining folds as the training set. 
   It then averages all $K$ scores to evaluate model performance.

3. WHY DO WE USE IT?
   A single train/test split might end up being unusually easy or hard by luck. 
   Cross-validation tests the model on all data parts, eliminating evaluation bias.

4. REAL-LIFE EXAMPLE:
   Testing a new soup recipe on 5 different guest groups on 5 separate nights 
   to get a reliable average review score.

5. SYNTAX:
   from sklearn.model_selection import cross_val_score
   scores = cross_val_score(model, X, y, cv=5, scoring='accuracy')

6. ONE EASY PROGRAM:
"""

import numpy as np
from sklearn.datasets import load_iris
from sklearn.model_selection import cross_val_score
from sklearn.neighbors import KNeighborsClassifier

# Load standard Iris dataset
iris = load_iris()
X = iris.data
y = iris.target

# 1. Instantiate the model (KNN with K=3)
model = KNeighborsClassifier(n_neighbors=3)

# 2. Compute 5-Fold Cross Validation scores
# cv=5 splits data into 5 folds, running 5 fit/test cycles
scores = cross_val_score(model, X, y, cv=5, scoring='accuracy')

print("5-Fold Accuracy Scores:", np.round(scores, 3))
print(f"Mean Accuracy Score    : {scores.mean() * 100:.2f}%")
print(f"Standard Deviation     : {scores.std() * 100:.2f}%")

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `cross_val_score(model, X, y, cv=5)`: Fits and evaluates the model 5 times.
   - `scores.mean()`: Calculates the average accuracy score across all 5 evaluation cycles.
   - `scores.std()`: Calculates variance deviation, indicating model prediction stability.

8. SHOW THE OUTPUT:
   5-Fold Accuracy Scores: [0.967 0.967 0.933 0.967 1.   ]
   Mean Accuracy Score    : 96.67%
   Standard Deviation     : 2.11%

9. EXPLAIN THE OUTPUT:
   The model achieved a reliable average accuracy score of 96.67% across all 5 folds, with a small standard deviation of 2.11% showing high consistency.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Run cross-validation with 10 folds (cv=10).
    scores_10 = cross_val_score(model, X, y, cv=10)
    print("10-Fold Average Accuracy:", round(scores_10.mean(), 4))

11. ONE SMALL CHALLENGE:
    Run cross-validation on a regression model using `scoring='neg_mean_squared_error'`.

12. COMMON MISTAKE:
    Performing feature scaling on the entire dataset *before* running cross-validation, which causes data leakage. (Use Pipeline instead!).

13. ONE INTERVIEW QUESTION:
    Question: What are the main benefits of K-Fold Cross-Validation?
    Answer: It uses the entire dataset for both training and testing across cycles, provides a robust average performance metric, and measures prediction stability (standard deviation).

14. SUMMARY:
   `cross_val_score()` runs $K$ iterations of training/evaluation folds to compute a bias-free average performance score.
"""

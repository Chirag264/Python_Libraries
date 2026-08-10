r"""
===============================================================================
SCIKIT-LEARN COMPLETE JOURNEY: 09_KNN.py
===============================================================================
Lesson 9: Instance-Based Classification with K-Nearest Neighbors (KNN)
===============================================================================

1. TOPIC NAME:
   K-Nearest Neighbors (`KNeighborsClassifier()`, `n_neighbors`)

2. SIMPLE EXPLANATION:
   KNN is a simple, instance-based classification algorithm. 
   To classify a new data point, KNN looks at the $K$ closest training data points (neighbors) 
   on a coordinate grid. 
   It counts their class labels and assigns the most common class label (majority vote) 
   to the new data point.

3. WHY DO WE USE IT?
   KNN is intuitive, has no training phase, and works well for complex, non-linear 
   decision boundaries.

4. REAL-LIFE EXAMPLE:
   Moving into a new neighborhood and asking your 3 nearest neighbors how they vote 
   to guess the political leaning of the local area.

5. SYNTAX:
   from sklearn.neighbors import KNeighborsClassifier
   model = KNeighborsClassifier(n_neighbors=3, metric='minkowski', p=2) # p=2 is Euclidean distance
   model.fit(X_train, y_train)

6. ONE EASY PROGRAM:
"""

import numpy as np
from sklearn.neighbors import KNeighborsClassifier

# Coordinates: X1 (Income), X2 (Age) -> target (y: 1 = Premium Member, 0 = Basic Member)
X = np.array([
    [10, 20],
    [15, 22],
    [50, 45],
    [60, 48],
    [12, 25],
    [55, 40]
])
y = np.array([0, 0, 1, 1, 0, 1])

# 1. Instantiate the KNN model with K=3 neighbors
model = KNeighborsClassifier(n_neighbors=3)

# 2. Fit/Train the model (saves dataset coordinates)
model.fit(X, y)

# 3. Predict label for new customer with Income=14, Age=21
new_customer = np.array([[14, 21]])
prediction = model.predict(new_customer)

# 4. Predict probability scores
probabilities = model.predict_proba(new_customer)[0]

print(f"Prediction for new customer: Class {prediction[0]}")
print(f"Confidence of being Basic (0): {probabilities[0] * 100:.1f}%")
print(f"Confidence of being Premium (1): {probabilities[1] * 100:.1f}%")

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `KNeighborsClassifier(n_neighbors=3)`: Configures the model to look at the 3 nearest points.
   - `model.fit(X, y)`: Stores data points on a coordinate coordinate grid.
   - `model.predict([[14, 21]])`: Calculates distances to all points, finds 3 closest neighbors, and returns majority label.

8. SHOW THE OUTPUT:
   Prediction for new customer: Class 0
   Confidence of being Basic (0): 100.0%
   Confidence of being Premium (1): 0.0%

9. EXPLAIN THE OUTPUT:
   The 3 closest neighbors to point (14, 21) are (10, 20), (15, 22), and (12, 25). All three are class `0`, so the vote is 100% in favor of class `0`.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Predict class for Income=58, Age=42.
    pred_premium = model.predict(np.array([[58, 42]]))[0]
    print("Class Prediction:", pred_premium)

11. ONE SMALL CHALLENGE:
    Compare classification output when `n_neighbors=1` versus `n_neighbors=5`.

12. COMMON MISTAKE:
    Forgetting to scale features before training KNN. Features with larger ranges (Income) will dominate distance calculations over smaller features (Age). Always apply `StandardScaler` first!

13. ONE INTERVIEW QUESTION:
    Question: How does the choice of K parameter affect KNN model complexity?
    Answer: A small K (e.g. K=1) makes the model complex and sensitive to noise (overfitting), whereas a large K makes the model smooth and stable but potentially blind to local patterns (underfitting).

14. SUMMARY:
   `KNeighborsClassifier` classifies new data points using a majority vote of its $K$ nearest coordinate neighbors.
"""

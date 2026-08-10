r"""
===============================================================================
SCIKIT-LEARN COMPLETE JOURNEY: 13_SVM.py
===============================================================================
Lesson 13: Support Vector Machines (SVM)
===============================================================================

1. TOPIC NAME:
   Support Vector Machines (`SVC()`, `kernel='linear'|'rbf'`, margins)

2. SIMPLE EXPLANATION:
   SVM is a powerful supervised algorithm used for classification. 
   It plots data coordinates in multi-dimensional space and finds the **decision boundary** (hyperplane) 
   that separates the target classes with the maximum possible empty space (margin) between them. 
   Points on the margin boundary are called **support vectors**.

3. WHY DO WE USE IT?
   SVM works exceptionally well on clean datasets with distinct boundaries, 
   and handles non-linear boundaries using the "kernel trick" (RBF kernel).

4. REAL-LIFE EXAMPLE:
   Building a fence between two herds of cattle so that the fence is placed exactly 
   midway between the closest cow of each herd.

5. SYNTAX:
   from sklearn.svm import SVC
   model = SVC(kernel='linear', C=1.0)
   model.fit(X_train, y_train)

6. ONE EASY PROGRAM:
"""

import numpy as np
from sklearn.svm import SVC

# Coordinates: X1 (Weight), X2 (Height) -> Species (y: 1=Dog, 0=Cat)
X = np.array([
    [4, 15],
    [5, 18],
    [20, 45],
    [25, 52],
    [6, 20],
    [22, 48]
])
y = np.array([0, 0, 1, 1, 0, 1])

# 1. Instantiate the SVM classifier with linear kernel
model = SVC(kernel='linear', C=1.0)

# 2. Fit/Train the model
model.fit(X, y)

# 3. Print the support vector coordinates
print("Support Vectors Found:\n", model.support_vectors_)

# 4. Predict output for new animal: Weight=18, Height=40
new_animal = np.array([[18, 40]])
prediction = model.predict(new_animal)

print(f"\nPrediction for Weight=18, Height=40: Class {prediction[0]}")

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `SVC(kernel='linear')`: Initializes Support Vector Classifier with a straight line boundary.
   - `model.fit(X, y)`: Computes the optimal hyperplane that maximizes separation margin.
   - `model.support_vectors_`: Returns coordinates of the closest points defining the margin boundaries.

8. SHOW THE OUTPUT:
   Support Vectors Found:
    [[ 6. 20.]
    [20. 45.]]

   Prediction for Weight=18, Height=40: Class 1

9. EXPLAIN THE OUTPUT:
   The SVM model identified the points (6,20) and (20,45) as support vectors and predicted the new animal as class 1 (Dog).

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: SVM classifier using RBF kernel (kernel='rbf').
    rbf_model = SVC(kernel='rbf')
    rbf_model.fit(X, y)
    print("RBF SVM fitted successfully!")

11. ONE SMALL CHALLENGE:
    Compare classification outputs when setting penalty factor `C=0.01` (soft margin) vs `C=100.0` (hard margin).

12. COMMON MISTAKE:
    Forgetting to standardize features before fitting an SVM. Like KNN, SVM is sensitive to feature scales since it relies on geometric distances.

13. ONE INTERVIEW QUESTION:
    Question: What is the "Kernel Trick" in Support Vector Machines?
    Answer: The kernel trick projects low-dimensional, non-linearly separable data into a higher-dimensional space where it becomes linearly separable, without computing the high-dimensional coordinates explicitly.

14. SUMMARY:
   `SVC` finds the optimal linear or non-linear decision boundary hyperplane that maximizes class margins.
"""

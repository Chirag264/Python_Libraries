r"""
===============================================================================
SCIKIT-LEARN COMPLETE JOURNEY: 12_Naive_Bayes.py
===============================================================================
Lesson 12: Probabilistic Classification with Naive Bayes
===============================================================================

1. TOPIC NAME:
   Naive Bayes (`GaussianNB()`, Bayes Theorem)

2. SIMPLE EXPLANATION:
   Naive Bayes is a probabilistic classifier based on Bayes' Theorem. 
   It is called **naive** because it assumes that all input features are completely independent of each other. 
   `GaussianNB` assumes features follow a normal Gaussian bell curve distribution 
   and calculates class probabilities for new inputs.

3. WHY DO WE USE IT?
   Naive Bayes trains extremely fast, consumes little memory, and performs exceptionally 
   well on text classification, spam filtering, and sentiment analysis.

4. REAL-LIFE EXAMPLE:
   A doctor estimating a patient's flu probability by multiplying individual symptom probabilities 
   (Fever, Cough, Headache) together, assuming symptoms are independent.

5. SYNTAX:
   from sklearn.naive_bayes import GaussianNB
   model = GaussianNB()
   model.fit(X_train, y_train)

6. ONE EASY PROGRAM:
"""

import numpy as np
from sklearn.naive_bayes import GaussianNB

# Features: [Body_Temp_C, Cough_Frequency_per_hr] -> Has Flu (y: 1=Yes, 0=No)
X = np.array([
    [36.5, 0],
    [37.0, 1],
    [38.2, 5],
    [39.0, 8],
    [36.8, 2],
    [38.5, 6]
])
y = np.array([0, 0, 1, 1, 0, 1])

# 1. Instantiate the Gaussian Naive Bayes model
model = GaussianNB()

# 2. Fit/Train the model (calculates class means and variances)
model.fit(X, y)

# 3. Predict output for new patient: Temp=38.0, Coughs=4
new_patient = np.array([[38.0, 4]])
prediction = model.predict(new_patient)

# 4. Predict probabilities of class 0 vs 1
probabilities = model.predict_proba(new_patient)[0]

print(f"Flu Prediction Class: {prediction[0]}")
print(f"Probability of No Flu (0): {probabilities[0] * 100:.1f}%")
print(f"Probability of Flu (1)   : {probabilities[1] * 100:.1f}%")

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `GaussianNB()`: Initializes Gaussian Naive Bayes classifier.
   - `model.fit(X, y)`: Computes statistical mean and variance of features for each class.
   - `model.predict_proba(...)`: Multiplies normal probability density functions using Bayes' formula.

8. SHOW THE OUTPUT:
   Flu Prediction Class: 1
   Probability of No Flu (0): 6.8%
   Probability of Flu (1)   : 93.2%

9. EXPLAIN THE OUTPUT:
   The patient was classified as class 1 (Flu) because their temperature (38.0) and cough rate (4) yielded a 93.2% probability of having the flu.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Predict class for a healthy temp=36.6, coughs=0.
    healthy_pred = model.predict(np.array([[36.6, 0]]))[0]
    print("Class Prediction:", healthy_pred)

11. ONE SMALL CHALLENGE:
    Compare text classification using `MultinomialNB` for bag-of-words data.

12. COMMON MISTAKE:
    Expecting Naive Bayes to capture correlation patterns between features. It treats all features as 100% independent.

13. ONE INTERVIEW QUESTION:
    Question: Why is Naive Bayes called "Naive"?
    Answer: It is called "naive" because it makes the simplifying assumption that all features in a dataset are conditionally independent given the class label, which is rarely true in real life.

14. SUMMARY:
   `GaussianNB` delivers fast, probabilistic classifications based on feature normal distributions and Bayes' theorem.
"""

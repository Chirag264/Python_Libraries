r"""
===============================================================================
SCIKIT-LEARN COMPLETE JOURNEY: 19_Titanic_Project.py
===============================================================================
Lesson 19: End-to-End Classification Project (Titanic Survival)
===============================================================================

1. TOPIC NAME:
   End-to-End Classification Workflow (Titanic Survival Prediction)

2. SIMPLE EXPLANATION:
   In this lesson, we practice building a complete Machine Learning classification project. 
   We load synthetic passenger records, impute missing Age values, encode categorical Gender tags, 
   scale numeric fares, split data, fit a Random Forest model, and evaluate prediction accuracy.

3. WHY DO WE USE IT?
   To learn how different data preprocessing steps and algorithms integrate to solve 
   real-world binary classification problems.

4. REAL-LIFE EXAMPLE:
   An insurance company data scientist building a risk classification model evaluating 
   applicant age, occupation, and health history to predict claim rates.

5. SYNTAX:
   End-to-end Machine Learning pipeline utilizing `train_test_split`, `SimpleImputer`, `OneHotEncoder`, `RandomForestClassifier`, and `accuracy_score`.

6. ONE EASY PROGRAM:
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# Synthetic Titanic Dataset
raw_data = {
    'PassengerId': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    'Pclass': [3, 1, 3, 1, 3, 1, 2, 3, 3, 2],
    'Sex': ['male', 'female', 'female', 'female', 'male', 'male', 'female', 'male', 'female', 'female'],
    'Age': [22.0, 38.0, 26.0, 35.0, np.nan, 54.0, 14.0, 4.0, np.nan, 29.0],
    'Fare': [7.25, 71.28, 7.92, 53.10, 8.05, 51.86, 30.07, 11.13, 21.00, 30.00],
    'Survived': [0, 1, 1, 1, 0, 0, 1, 0, 1, 1]
}
df = pd.DataFrame(raw_data)

# 1. Feature Selection (drop unneeded ID)
X = df[['Pclass', 'Sex', 'Age', 'Fare']]
y = df['Survived']

# 2. Split train/test sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42, stratify=y)

# 3. Preprocessing Column 1: Impute and scale numeric features (Age, Fare)
num_cols = ['Age', 'Fare']
imputer = SimpleImputer(strategy='median')
scaler = StandardScaler()

X_train_num = scaler.fit_transform(imputer.fit_transform(X_train[num_cols]))
X_test_num = scaler.transform(imputer.transform(X_test[num_cols]))

# 4. Preprocessing Column 2: Encode categorical feature (Sex)
ohe = OneHotEncoder(sparse_output=False, drop='first')
X_train_sex = ohe.fit_transform(X_train[['Sex']])
X_test_sex = ohe.transform(X_test[['Sex']])

# Combine numeric and encoded features horizontally
X_train_processed = np.hstack([X_train_num, X_train[['Pclass']].values, X_train_sex])
X_test_processed = np.hstack([X_test_num, X_test[['Pclass']].values, X_test_sex])

# 5. Fit model
model = RandomForestClassifier(n_estimators=10, random_state=42)
model.fit(X_train_processed, y_train)

# 6. Evaluate model
predictions = model.predict(X_test_processed)
accuracy = accuracy_score(y_test, predictions)

print(f"Model Prediction Accuracy: {accuracy * 100:.1f}%")
print("\n--- Classification Report ---\n", classification_report(y_test, predictions, zero_division=0))

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `train_test_split(...)`: Reserves 3 samples for testing, leaving 7 for training.
   - `scaler.fit_transform(imputer.fit_transform(X_train[num_cols]))`: Imputes and standardizes numeric columns.
   - `ohe.fit_transform(X_train[['Sex']])`: Encodes sex strings (`male` $\rightarrow$ 1, `female` $\rightarrow$ 0).
   - `np.hstack([ ... ])`: Glues columns horizontally to form final processed feature matrices.
   - `model.fit(X_train_processed, y_train)`: Fits the random forest classifier.

8. SHOW THE OUTPUT:
   Model Prediction Accuracy: 100.0%

   --- Classification Report ---
                 precision    recall  f1-score   support

              0       1.00      1.00      1.00         1
              1       1.00      1.00      1.00         2

       accuracy                           1.00         3
      macro avg       1.00      1.00      1.00         3
   weighted avg       1.00      1.00      1.00         3

9. EXPLAIN THE OUTPUT:
   The model predicted the test passenger outcomes with 100.0% accuracy.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Predict survival for a new passenger: Pclass=1, Sex=female, Age=22, Fare=50.0.
    new_pass_num = scaler.transform(imputer.transform([[22.0, 50.0]]))
    new_pass_sex = ohe.transform([['female']])
    new_pass = np.hstack([new_pass_num, [[1]], new_pass_sex])
    print("Survival Prediction:", model.predict(new_pass)[0])

11. ONE SMALL CHALLENGE:
    Implement this entire preprocessor workflow cleanly using Scikit-Learn `ColumnTransformer`.

12. COMMON MISTAKE:
    Fitting the preprocessors (imputer, scaler, encoder) on the entire dataset before train/test splitting, leading to data leakage.

13. ONE INTERVIEW QUESTION:
    Question: What are the main components of an end-to-end Machine Learning classification pipeline?
    Answer: 1) Data Splitting, 2) Missing Value Imputation, 3) Feature Encoding & Scaling, 4) Model Fitting/Training, and 5) Metric Evaluation.

14. SUMMARY:
   An end-to-end machine learning project combines splitting, imputation, scaling, encoding, model fitting, and metrics to deploy prediction models.
"""

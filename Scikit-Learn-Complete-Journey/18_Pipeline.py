r"""
===============================================================================
SCIKIT-LEARN COMPLETE JOURNEY: 18_Pipeline.py
===============================================================================
Lesson 18: Creating Machine Learning Workflows with Pipelines
===============================================================================

1. TOPIC NAME:
   Scikit-Learn Pipelines (`Pipeline()`, `make_pipeline()`)

2. SIMPLE EXPLANATION:
   A Pipeline glues multiple data preprocessing steps (imputing, scaling, encoding) 
   and a final machine learning estimator model together into a single unified object. 
   When you call `pipeline.fit()`, it automatically fits and transforms all preprocessing steps 
   before training the final model. 
   When you call `pipeline.predict()`, it automatically applies those transforms to the test data.

3. WHY DO WE USE IT?
   Pipelines prevent data leakage, clean up code structure, and make exporting models 
   to production deployments simple.

4. REAL-LIFE EXAMPLE:
   An automated factory assembly line: raw parts enter, get cleaned, painted, and assembled 
   without manual human transport between stations.

5. SYNTAX:
   from sklearn.pipeline import Pipeline
   pipeline = Pipeline([
       ('imputer', SimpleImputer(strategy='median')),
       ('scaler', StandardScaler()),
       ('classifier', RandomForestClassifier())
   ])
   pipeline.fit(X_train, y_train)

6. ONE EASY PROGRAM:
"""

import numpy as np
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

# Synthetic customer dataset containing a missing NaN value
X = np.array([
    [25, 50],
    [30, 60],
    [np.nan, 30],
    [45, 120],
    [50, 140],
    [22, 45]
])
y = np.array([0, 0, 0, 1, 1, 0])

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# 1. Build the preprocessing and classification Pipeline workflow
model_pipeline = Pipeline([
    ('imputer', SimpleImputer(strategy='median')),  # Step 1: Fill missing values
    ('scaler', StandardScaler()),                    # Step 2: Scale features
    ('classifier', LogisticRegression())             # Step 3: Train model
])

# 2. Fit the entire pipeline in a single command
# Fits imputer, fits scaler, fits regression model on scaled data
model_pipeline.fit(X_train, y_train)

# 3. Predict output for new test sample
# Test data is automatically imputed and scaled before predicting!
predictions = model_pipeline.predict(X_test)
print("Pipeline Predictions on Test Set:", predictions)

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `Pipeline([ ... ])`: Defines sequence list of named tuple steps `('step_name', transformer_object)`.
   - `model_pipeline.fit(X_train)`: Fits the imputer and scaler, transforms data, and trains the model.
   - `model_pipeline.predict(X_test)`: Automatically runs `transform()` steps on test inputs before calling `predict()`.

8. SHOW THE OUTPUT:
   Pipeline Predictions on Test Set: [0 1]

9. EXPLAIN THE OUTPUT:
   The pipeline executed the complete workflow automatically and predicted the 2 test sample classes.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Get the score of the pipeline using pipeline.score().
    accuracy = model_pipeline.score(X_test, y_test)
    print("Test Accuracy Score:", round(accuracy, 2))

11. ONE SMALL CHALLENGE:
    Use `make_pipeline()` to instantiate a pipeline without writing step strings.

12. COMMON MISTAKE:
    Fitting steps manually outside the pipeline, causing code clutter and data leakage risk. Put all steps in the Pipeline!

13. ONE INTERVIEW QUESTION:
    Question: How do Pipelines prevent data leakage during Cross-Validation?
    Answer: Pipelines ensure preprocessing fits (like calculating mean/variance) are calculated purely inside the training folds during each CV loop rather than across the entire dataset.

14. SUMMARY:
   `Pipeline` links transformers and classifiers into a unified workflow, eliminating manual preprocessing steps.
"""

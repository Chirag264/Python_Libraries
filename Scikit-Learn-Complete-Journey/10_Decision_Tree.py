r"""
===============================================================================
SCIKIT-LEARN COMPLETE JOURNEY: 10_Decision_Tree.py
===============================================================================
Lesson 10: Rule-Based Classification with Decision Trees
===============================================================================

1. TOPIC NAME:
   Decision Trees (`DecisionTreeClassifier()`, `max_depth`, `criterion`)

2. SIMPLE EXPLANATION:
   A Decision Tree is a rule-based classification algorithm. 
   It splits data points by asking a series of binary Yes/No questions about feature values. 
   This creates a tree-like flowchart where the bottom nodes (leaves) hold the final class predictions. 
   We limit tree size using `max_depth` to prevent the tree from growing too complex.

3. WHY DO WE USE IT?
   Decision Trees are highly explainable. You can print out the exact rules/flowchart 
   the model uses to make predictions.

4. REAL-LIFE EXAMPLE:
   An automated bank loan flowchart checking: `Income > $50k?` $\rightarrow$ Yes $\rightarrow$ `Credit Score > 600?` $\rightarrow$ Yes $\rightarrow$ Approved.

5. SYNTAX:
   from sklearn.tree import DecisionTreeClassifier
   model = DecisionTreeClassifier(criterion='gini', max_depth=3)
   model.fit(X, y)

6. ONE EASY PROGRAM:
"""

import numpy as np
from sklearn.tree import DecisionTreeClassifier, export_text

# Features: Income ($1000s), Credit Score -> Loan Approved (y: 1=Yes, 0=No)
X = np.array([
    [30, 500],
    [40, 550],
    [80, 600],
    [90, 650],
    [50, 700]
])
y = np.array([0, 0, 1, 1, 1])

# 1. Instantiate the Decision Tree model limiting depth to 2
model = DecisionTreeClassifier(max_depth=2, random_state=42)

# 2. Fit/Train the model
model.fit(X, y)

# 3. Export and print the learned logic as plain text rules
tree_rules = export_text(model, feature_names=['Income', 'Credit_Score'])
print("--- Learned Decision Rules ---")
print(tree_rules)

# 4. Predict output for new applicant: Income=60, Credit Score=580
new_applicant = np.array([[60, 580]])
prediction = model.predict(new_applicant)
print(f"Prediction for new applicant: Class {prediction[0]}")

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `DecisionTreeClassifier(max_depth=2)`: Restricts rules to a maximum of 2 split levels.
   - `export_text(model)`: Translates internal mathematical split nodes into readable text rules.
   - `model.predict([[60, 580]])`: Traverses the text flowchart using the new applicant's numbers.

8. SHOW THE OUTPUT:
   --- Learned Decision Rules ---
   |--- Income <= 45.00
   |   |--- class: 0
   |--- Income >  45.00
   |   |--- class: 1

   Prediction for new applicant: Class 1

9. EXPLAIN THE OUTPUT:
   The tree found that splitting purely on `Income <= 45.00` separates class 0 from class 1. Because the applicant's income (60) is > 45, they are predicted as class 1 (Approved).

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Predict class for Income=35, Credit_Score=720.
    print("Class Prediction:", model.predict(np.array([[35, 720]]))[0])

11. ONE SMALL CHALLENGE:
    Export and save a visual plot of the tree using `sklearn.tree.plot_tree`.

12. COMMON MISTAKE:
    Leaving `max_depth=None`, which allows the tree to grow infinitely deep until it fits training data perfectly, causing high overfitting.

13. ONE INTERVIEW QUESTION:
    Question: What are the main parameters to prevent a Decision Tree from overfitting?
    Answer: Limiting `max_depth` (maximum levels), setting `min_samples_split` (minimum samples required to split a node), and `min_samples_leaf` (minimum samples required inside a leaf node).

14. SUMMARY:
   `DecisionTreeClassifier` builds binary flowchart split rules to classify features, regulated by `max_depth`.
"""

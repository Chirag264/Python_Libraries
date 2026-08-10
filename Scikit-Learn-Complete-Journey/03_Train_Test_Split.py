r"""
===============================================================================
SCIKIT-LEARN COMPLETE JOURNEY: 03_Train_Test_Split.py
===============================================================================
Lesson 3: Splitting Data into Training & Testing Sets
===============================================================================

1. TOPIC NAME:
   Dataset Splitting (`train_test_split()`, `test_size`, `random_state`, `stratify`)

2. SIMPLE EXPLANATION:
   To evaluate how well our machine learning models perform on unseen data, we must split 
   our master dataset into two separate piles:
   - **Training Set (e.g. 80%)**: Used to fit/train the model.
   - **Testing Set (e.g. 20%)**: Kept hidden during training, used purely to test prediction accuracy.

3. WHY DO WE USE IT?
   If we test the model on the same data it trained on, it will score high by simply 
   memorizing the answers (overfitting). Splitting guarantees a fair evaluation.

4. REAL-LIFE EXAMPLE:
   A student practicing with homework assignments, then sitting for a completely new, 
   unseen final exam to test real understanding.

5. SYNTAX:
   from sklearn.model_selection import train_test_split
   X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

6. ONE EASY PROGRAM:
"""

import numpy as np
from sklearn.model_selection import train_test_split

# Synthetic dataset: 10 samples (features X, binary labels y)
X = np.arange(20).reshape(10, 2)
y = np.array([0, 0, 0, 0, 0, 1, 1, 1, 1, 1])

print("Master X Matrix Shape:", X.shape)
print("Master y Vector Shape:", y.shape)

# Split dataset: 80% train, 20% test
# stratify=y ensures equal class distribution in train/test splits
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

print("\n--- Split Datasets ---")
print("X_train Shape :", X_train.shape)
print("X_test Shape  :", X_test.shape)
print("y_train Labels:", y_train)
print("y_test Labels :", y_test)

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `train_test_split(...)`: Randomly shuffles and splits feature matrix X and target labels y.
   - `test_size=0.2`: Reserves 20% of data (2 samples) for testing, leaving 80% (8 samples) for training.
   - `random_state=42`: Sets a random seed so the exact same split occurs every time you run the script.
   - `stratify=y`: Preserves class proportions (50% zero, 50% one) in both splits.

8. SHOW THE OUTPUT:
   Master X Matrix Shape: (10, 2)
   Master y Vector Shape: (10,)

   --- Split Datasets ---
   X_train Shape : (8, 2)
   X_test Shape  : (2, 2)
   y_train Labels: [0 1 0 1 1 0 1 0]
   y_test Labels : [0 1]

9. EXPLAIN THE OUTPUT:
   The master dataset of 10 rows was split cleanly into an 8-row training set and a 2-row testing set.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Split with test_size=0.3 (30% test).
    X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.3, random_state=42)
    print("Test Sample count:", X_te.shape[0])

11. ONE SMALL CHALLENGE:
    Explain the consequence of omitting the `random_state` parameter.

12. COMMON MISTAKE:
    Forgetting to match order: writing `X_train, y_train, X_test, y_test` (wrong!) instead of `X_train, X_test, y_train, y_test`.

13. ONE INTERVIEW QUESTION:
    Question: Why is the `stratify` parameter important in `train_test_split()`?
    Answer: Stratification ensures that train and test splits contain approximately the same percentage of target class labels as the complete dataset, which is critical for imbalanced classes.

14. SUMMARY:
   `train_test_split()` partitions features and labels into training and test subsets, ensuring a robust model evaluation.
"""

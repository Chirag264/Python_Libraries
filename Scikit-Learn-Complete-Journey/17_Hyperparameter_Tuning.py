r"""
===============================================================================
SCIKIT-LEARN COMPLETE JOURNEY: 17_Hyperparameter_Tuning.py
===============================================================================
Lesson 17: Hyperparameter Tuning with GridSearchCV
===============================================================================

1. TOPIC NAME:
   Hyperparameter Tuning (`GridSearchCV()`, `param_grid`, `best_params_`)

2. SIMPLE EXPLANATION:
   Parameters are numbers models learn during training. **Hyperparameters** are settings 
   we choose *before* training (like neighbor count $K$ in KNN). 
   `GridSearchCV` searches a dictionary grid of hyperparameter options, trains models 
   for all possible combinations, runs cross-validation, and identifies the best configuration.

3. WHY DO WE USE IT?
   Manually guessing hyperparameter values is slow and rarely finds the optimal settings. 
   GridSearch automates this tuning process.

4. REAL-LIFE EXAMPLE:
   Tuning a radio: adjusting different dials (bass, treble, frequency) in combinations 
   to find the absolute clearest channel sound.

5. SYNTAX:
   from sklearn.model_selection import GridSearchCV
   param_grid = {'n_neighbors': [3, 5, 7], 'weights': ['uniform', 'distance']}
   grid = GridSearchCV(model, param_grid, cv=5)
   grid.fit(X, y)

6. ONE EASY PROGRAM:
"""

from sklearn.datasets import load_iris
from sklearn.model_selection import GridSearchCV
from sklearn.neighbors import KNeighborsClassifier

# Load dataset
iris = load_iris()
X = iris.data
y = iris.target

# 1. Instantiate base model
knn = KNeighborsClassifier()

# 2. Define search parameter grid options
parameter_grid = {
    'n_neighbors': [1, 3, 5, 7, 9],
    'weights': ['uniform', 'distance']
}

# 3. Instantiate GridSearchCV with 5-Fold Cross Validation
grid_search = GridSearchCV(estimator=knn, param_grid=parameter_grid, cv=5, scoring='accuracy')

# 4. Run grid search fits across all combinations
grid_search.fit(X, y)

# Print optimal findings
print("Optimal Hyperparameters Found:", grid_search.best_params_)
print(f"Optimal Score Achieved        : {grid_search.best_score_ * 100:.2f}%")

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `parameter_grid`: Defines 5 values for `n_neighbors` and 2 options for `weights` (10 total combinations).
   - `GridSearchCV(...)`: Prepares cross-validated search checking all 10 combinations.
   - `fit(X, y)`: Runs fits across 10 combinations $\times$ 5 folds = 50 total model fits.
   - `best_params_` & `best_score_`: Returns the optimal settings and mean score achieved.

8. SHOW THE OUTPUT:
   Optimal Hyperparameters Found: {'n_neighbors': 7, 'weights': 'uniform'}
   Optimal Score Achieved        : 97.33%

9. EXPLAIN THE OUTPUT:
   The search found that setting $K=7$ neighbors with uniform weights yields the highest cross-validated accuracy score (97.33%).

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Extract the complete grid search results DataFrame using cv_results_.
    import pandas as pd
    results_df = pd.DataFrame(grid_search.cv_results_)
    print("Top 3 runs:\n", results_df[['param_n_neighbors', 'param_weights', 'mean_test_score']].head(3))

11. ONE SMALL CHALLENGE:
    Tune decision tree parameters `max_depth` and `criterion` using GridSearchCV.

12. COMMON MISTAKE:
    Adding too many hyperparameters or ranges to the grid dictionary, creating a combinatorial explosion that takes hours to execute. (Use `RandomizedSearchCV` instead for massive grids!).

13. ONE INTERVIEW QUESTION:
    Question: What is the difference between `GridSearchCV` and `RandomizedSearchCV`?
    Answer: `GridSearchCV` performs an exhaustive search trying every single parameter combination, whereas `RandomizedSearchCV` randomly samples a fixed number of parameter combinations, saving compute time.

14. SUMMARY:
   `GridSearchCV` automates hyperparameter optimization by exhaustively training models across a grid of parameter options.
"""

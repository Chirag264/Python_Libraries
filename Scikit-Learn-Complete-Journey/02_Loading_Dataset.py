r"""
===============================================================================
SCIKIT-LEARN COMPLETE JOURNEY: 02_Loading_Dataset.py
===============================================================================
Lesson 2: Loading & Understanding Built-in Datasets
===============================================================================

1. TOPIC NAME:
   Loading Built-in Toy Datasets (`load_iris()`, Bunch object, `.data`, `.target`)

2. SIMPLE EXPLANATION:
   Scikit-Learn comes pre-packaged with helper functions (under `sklearn.datasets`) 
   to load small, clean toy datasets for testing machine learning algorithms. 
   These datasets are returned as a dictionary-like object called a **Bunch object**.

3. WHY DO WE USE IT?
   To practice, benchmark, and debug algorithms immediately without finding, 
   downloading, and cleaning external CSV files from the internet.

4. REAL-LIFE EXAMPLE:
   A ready-to-assemble Lego kit packaged with everything you need to start building, 
   instead of searching for individual parts.

5. SYNTAX:
   from sklearn.datasets import load_iris
   dataset = load_iris()
   X = dataset.data
   y = dataset.target

6. ONE EASY PROGRAM:
"""

from sklearn.datasets import load_iris

# 1. Load the pre-packaged Iris flower dataset
iris = load_iris()

# The dataset is a "Bunch" object (dict-like)
print("Dataset Object Type:", type(iris))

# 2. Extract feature matrix X and target labels y
X = iris.data
y = iris.target

print("\n--- Iris Dataset Information ---")
print("Feature Names  :", iris.feature_names)
print("Target Names   :", iris.target_names)
print("X Matrix Shape :", X.shape)
print("y Vector Shape :", y.shape)

# Show first 3 rows of data
print("\nFirst 3 rows of X:\n", X[:3])
print("First 3 labels of y:", y[:3])

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `load_iris()`: Loads the dataset Bunch object containing iris flower dimensions.
   - `iris.data`: Features matrix (sepal length, sepal width, petal length, petal width).
   - `iris.target`: Classification labels (`0` = setosa, `1` = versicolor, `2` = virginica).
   - `X.shape`: Returns shape of matrix `(150 samples, 4 features)`.

8. SHOW THE OUTPUT:
   Dataset Object Type: <class 'sklearn.utils._bunch.Bunch'>

   --- Iris Dataset Information ---
   Feature Names  : ['sepal length (cm)', 'sepal width (cm)', 'petal length (cm)', 'petal width (cm)']
   Target Names   : ['setosa' 'versicolor' 'virginica']
   X Matrix Shape : (150, 4)
   y Vector Shape : (150,)

   First 3 rows of X:
    [[5.1 3.5 1.4 0.2]
    [4.9 3.  1.4 0.2]
    [4.7 3.2 1.3 0.2]]
   First 3 labels of y: [0 0 0]

9. EXPLAIN THE OUTPUT:
   The dataset contains 150 rows/samples of flower measurements across 4 columns/features.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Load built-in diabetes regression dataset.
    from sklearn.datasets import load_diabetes
    diabetes = load_diabetes()
    print("Diabetes Feature Count:", len(diabetes.feature_names))

11. ONE SMALL CHALLENGE:
    Load the iris dataset directly as a Pandas DataFrame using `load_iris(as_frame=True)`.

12. COMMON MISTAKE:
    Confusing `dataset.feature_names` (string names of columns) with `dataset.data` (actual numerical matrix array).

13. ONE INTERVIEW QUESTION:
    Question: How do you load Scikit-Learn toy datasets directly as Pandas DataFrames?
    Answer: By passing `as_frame=True` to the load function, for example: `load_iris(as_frame=True)`.

14. SUMMARY:
   Scikit-Learn pre-packaged datasets are loaded as Bunch objects containing `.data` features and `.target` labels.
"""

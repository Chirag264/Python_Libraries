r"""
===============================================================================
NUMPY COMPLETE JOURNEY: 09_Mathematical_Functions.py
===============================================================================
Lesson 9: Essential Mathematical Functions (sqrt, exp, log, sin, maximum)
===============================================================================

1. TOPIC NAME:
   Mathematical Universal Functions (`np.sqrt`, `np.exp`, `np.log`, `np.sin`, `np.maximum`)

2. SIMPLE EXPLANATION:
   NumPy comes with built-in mathematical functions that operate element-by-element 
   on arrays. We can calculate square roots, natural logarithms, exponents, 
   trigonometric values, or maximum comparisons across millions of numbers instantly.

3. WHY DO WE USE IT?
   Machine learning algorithms use math functions everywhere (e.g. activation functions 
   like Sigmoid using `np.exp()`, loss functions using `np.log()`, ReLU using `np.maximum()`).

4. REAL-LIFE EXAMPLE:
   Using a scientific calculator to press the `sqrt` button on 1,000 test scores all at once.

5. SYNTAX:
   np.sqrt(arr)
   np.exp(arr)
   np.log(arr)
   np.sin(arr)
   np.maximum(arr, threshold)

6. ONE EASY PROGRAM:
"""

import numpy as np

numbers = np.array([1.0, 4.0, 9.0, 16.0])
print("Original Numbers:", numbers)

# 1. Square Root
print("Square Root (np.sqrt) :", np.sqrt(numbers))

# 2. Natural Exponential (e^x)
print("Exponential (np.exp)  :", np.round(np.exp(numbers[:2]), 2))

# 3. Natural Logarithm (ln x)
print("Natural Log (np.log)  :", np.round(np.log(numbers), 2))

# 4. Element-wise Maximum (ReLU activation thresholding at 0)
mixed_values = np.array([-5, 10, -2, 8])
relu_output = np.maximum(mixed_values, 0)
print("\nElement-wise Max (np.maximum with 0):", relu_output)

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `np.sqrt(numbers)`: Calculates square root of each number: `[1.0, 2.0, 3.0, 4.0]`.
   - `np.exp(numbers[:2])`: Calculates $e^x$ for 1.0 and 4.0.
   - `np.log(numbers)`: Calculates natural logarithm $\ln(x)$ for each element.
   - `np.maximum(mixed_values, 0)`: Compares each item against 0, replacing negative values with 0.

8. SHOW THE OUTPUT:
   Original Numbers: [ 1.  4.  9. 16.]
   Square Root (np.sqrt) : [1. 2. 3. 4.]
   Exponential (np.exp)  : [ 2.72 54.6 ]
   Natural Log (np.log)  : [0.   1.39 2.2  2.77]

   Element-wise Max (np.maximum with 0): [ 0 10  0  8]

9. EXPLAIN THE OUTPUT:
   Square roots, exponents, logarithms, and maximum thresholding are applied to every element in parallel.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Given scores = np.array([25.0, 36.0, 49.0]), find their square roots.
    scores = np.array([25.0, 36.0, 49.0])
    print("Square roots:", np.sqrt(scores))

11. ONE SMALL CHALLENGE:
    Create an array `x = np.array([-10, 5, -3, 12])` and use `np.maximum()` to replace any number smaller than 5 with 5.

12. COMMON MISTAKE:
    Taking `np.log(0)` or `np.log(-1)`, which results in `-inf` or `nan` warnings because logarithm is undefined for non-positive numbers.

13. ONE INTERVIEW QUESTION:
    Question: How is `np.maximum(a, b)` different from `np.max(a)`?
    Answer: `np.max(a)` finds the single overall maximum scalar value in an array, while `np.maximum(a, b)` compares two arrays or an array and scalar element-by-element.

14. SUMMARY:
   `np.sqrt`, `np.exp`, `np.log`, and `np.maximum` provide high-speed vectorized mathematical operations across arrays.
"""

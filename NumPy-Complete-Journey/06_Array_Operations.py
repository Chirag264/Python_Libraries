r"""
===============================================================================
NUMPY COMPLETE JOURNEY: 06_Array_Operations.py
===============================================================================
Lesson 6: Element-Wise Array Arithmetic & Vectorized Operations
===============================================================================

1. TOPIC NAME:
   Vectorized Element-Wise Arithmetic (`+`, `-`, `*`, `/`, `np.dot`)

2. SIMPLE EXPLANATION:
   In Python, to add numbers in two lists together, you have to write a loop. 
   In NumPy, arithmetic operations are automatically applied to every element in the array simultaneously! 
   This is called element-wise vectorization.

3. WHY DO WE USE IT?
   Instead of writing slow `for` loops to modify data item by item, 
   vectorized operations calculate millions of additions or multiplications in a fraction of a second.

4. REAL-LIFE EXAMPLE:
   Imagine a store manager increasing prices of 10,000 items by 5%. 
   Instead of updating every price tag individually, NumPy updates the entire inventory list at once.

5. SYNTAX:
   arr + scalar
   arr1 + arr2
   arr1 * arr2
   np.dot(arr1, arr2)

6. ONE EASY PROGRAM:
"""

import numpy as np

a = np.array([10, 20, 30, 40])
b = np.array([1,  2,  3,  4])

print("Array A:", a)
print("Array B:", b)

# Element-wise operations
print("\nAddition (a + b)      :", a + b)
print("Subtraction (a - b)   :", a - b)
print("Multiplication (a * b):", a * b)
print("Division (a / 2)      :", a / 2)

# Matrix Dot Product (Vector Dot Product)
dot_product = np.dot(a, b)
print("\nDot Product np.dot(a, b):", dot_product)

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `a + b`: Adds matching elements: `[10+1, 20+2, 30+3, 40+4] = [11, 22, 33, 44]`.
   - `a - b`: Subtracts matching elements: `[10-1, 20-2, 30-3, 40-4] = [9, 18, 27, 36]`.
   - `a * b`: Multiplies matching elements: `[10*1, 20*2, 30*3, 40*4] = [10, 40, 90, 160]`.
   - `a / 2`: Divides every element in `a` by scalar number 2: `[5.0, 10.0, 15.0, 20.0]`.
   - `np.dot(a, b)`: Multiplies matching elements and sums them up: `(10*1) + (20*2) + (30*3) + (40*4) = 300`.

8. SHOW THE OUTPUT:
   Array A: [10 20 30 40]
   Array B: [1  2 3 4]

   Addition (a + b)      : [11 22 33 44]
   Subtraction (a - b)   : [9 18 27 36]
   Multiplication (a * b): [ 10  40  90 160]
   Division (a / 2)      : [ 5. 10. 15. 20.]

   Dot Product np.dot(a, b): 300

9. EXPLAIN THE OUTPUT:
   Arithmetic is performed directly position-by-position without writing loops. `np.dot` computes the scalar sum of products.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Given arr = np.array([5, 10, 15]), multiply every element by 3.
    practice_arr = np.array([5, 10, 15])
    print("Multiplied by 3:", practice_arr * 3)

11. ONE SMALL CHALLENGE:
    Create two arrays `u = np.array([2, 4])` and `v = np.array([3, 5])`, and calculate their dot product using `np.dot()`.

12. COMMON MISTAKE:
    Confusing element-wise multiplication `a * b` with matrix dot product `np.dot(a, b)`. `a * b` multiplies elements position-by-position, while `np.dot` performs matrix dot multiplication.

13. ONE INTERVIEW QUESTION:
    Question: What happens when you add a scalar number (like `5`) to a 2D NumPy array?
    Answer: NumPy uses Broadcasting to automatically add `5` to every element in the 2D array.

14. SUMMARY:
   NumPy performs fast element-wise arithmetic and linear algebra operations without requiring explicit Python loops.
"""

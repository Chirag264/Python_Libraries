r"""
===============================================================================
NUMPY COMPLETE JOURNEY: 03_Array_Properties.py
===============================================================================
Lesson 3: Inspecting Array Properties (ndim, shape, size, dtype)
===============================================================================

1. TOPIC NAME:
   Array Attributes & Properties (`ndim`, `shape`, `size`, `dtype`)

2. SIMPLE EXPLANATION:
   Array properties are special information variables attached to every NumPy array. 
   They tell us how many dimensions the array has (`ndim`), its exact row and column structure (`shape`), 
   how many total numbers are inside it (`size`), and what type of numbers they are (`dtype`).

3. WHY DO WE USE IT?
   Before doing math on a table or feeding image pixels into a machine learning model, 
   we must verify that the matrix dimensions and number data types match what the algorithm expects.

4. REAL-LIFE EXAMPLE:
   Think of buying a shipping cardboard box:
   - `ndim`: Is it a flat sheet (1D), a box (2D), or a container (3D)?
   - `shape`: Height and Width of the box (e.g. 3 rows by 4 columns).
   - `size`: How many items fit inside the box in total.
   - `dtype`: What is inside? (Glass, Steel, Wood).

5. SYNTAX:
   arr.ndim
   arr.shape
   arr.size
   arr.dtype

6. ONE EASY PROGRAM:
"""

import numpy as np

# Creating a 2D matrix (2 rows, 3 columns)
matrix = np.array([[10, 20, 30],
                   [40, 50, 60]], dtype=np.int32)

print("Matrix Array:\n", matrix)
print("1. Number of Dimensions (ndim):", matrix.ndim)
print("2. Shape of Array (shape)      :", matrix.shape)
print("3. Total Elements (size)       :", matrix.size)
print("4. Data Type (dtype)           :", matrix.dtype)

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `matrix = np.array([[...], [...]], dtype=np.int32)`: Creates a 2-dimensional array of 32-bit integers.
   - `matrix.ndim`: Checks dimensions. Returns `2` (since it has rows and columns).
   - `matrix.shape`: Returns a tuple `(2, 3)` indicating 2 rows and 3 columns.
   - `matrix.size`: Calculates total element count: `2 rows * 3 cols = 6`.
   - `matrix.dtype`: Shows data type of elements (`int32`).

8. SHOW THE OUTPUT:
   Matrix Array:
    [[10 20 30]
    [40 50 60]]
   1. Number of Dimensions (ndim): 2
   2. Shape of Array (shape)      : (2, 3)
   3. Total Elements (size)       : 6
   4. Data Type (dtype)           : int32

9. EXPLAIN THE OUTPUT:
   The output confirms the matrix has 2 dimensions, 2 rows, 3 columns, 6 elements total, stored as 32-bit integers.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Create a 1D array arr = np.array([5, 10, 15, 20]) and print its shape and dtype.
    sample = np.array([5, 10, 15, 20])
    print("Sample Shape:", sample.shape)
    print("Sample DataType:", sample.dtype)

11. ONE SMALL CHALLENGE:
    Create a 2D array with 3 rows and 2 columns containing float numbers, then print its size.

12. COMMON MISTAKE:
    Writing `shape()` with parentheses instead of `shape`. `shape`, `ndim`, `size`, and `dtype` are ATTRIBUTES, not functions! Do not put `()` after them.

13. ONE INTERVIEW QUESTION:
    Question: What does `arr.shape` return for a 1D array versus a 2D array?
    Answer: For a 1D array of length N, `arr.shape` returns `(N,)`. For a 2D array with R rows and C columns, `arr.shape` returns `(R, C)`.

14. SUMMARY:
   `ndim`, `shape`, `size`, and `dtype` are core array attributes for inspecting dimensions, element counts, and data types.
"""

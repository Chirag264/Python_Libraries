r"""
===============================================================================
NUMPY COMPLETE JOURNEY: 07_Reshape.py
===============================================================================
Lesson 7: Reshaping Arrays (Changing Dimensions without Modifying Data)
===============================================================================

1. TOPIC NAME:
   Reshaping & Flattening Arrays (`reshape`, `ravel`)

2. SIMPLE EXPLANATION:
   Reshaping means changing the shape (rows and columns) of an array without changing 
   the actual numbers inside it. For example, turning a 1D vector of 6 elements into 
   a 2D matrix of 2 rows and 3 columns. `ravel()` does the opposite, flattening a 2D matrix back into a 1D vector.

3. WHY DO WE USE IT?
   Machine learning algorithms require input data in specific shapes (e.g., image pixels 
   reshaped into `(Batch_Size, Height, Width)`). Reshaping aligns data shapes easily.

4. REAL-LIFE EXAMPLE:
   Imagine arranging 6 chairs in a single long row (1x6). You can rearrange those same 
   6 chairs into 2 rows of 3 chairs each (2x3). The chairs remain identical!

5. SYNTAX:
   arr.reshape(new_rows, new_cols)
   arr.ravel()

6. ONE EASY PROGRAM:
"""

import numpy as np

# Create a 1D array of 6 numbers
arr_1d = np.array([1, 2, 3, 4, 5, 6])
print("Original 1D Array:", arr_1d)

# Reshape 1D array into 2D matrix (2 rows, 3 columns)
matrix_2d = arr_1d.reshape(2, 3)
print("\nReshaped 2D Matrix (2x3):\n", matrix_2d)

# Flatten 2D matrix back into 1D using ravel()
flattened = matrix_2d.ravel()
print("\nFlattened 1D Array:", flattened)

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `arr_1d = np.array([1, 2, 3, 4, 5, 6])`: Creates a 1D array with 6 elements.
   - `matrix_2d = arr_1d.reshape(2, 3)`: Rearranges the 6 numbers into 2 rows and 3 columns.
   - `flattened = matrix_2d.ravel()`: Converts the 2D matrix back into a 1D vector.

8. SHOW THE OUTPUT:
   Original 1D Array: [1 2 3 4 5 6]

   Reshaped 2D Matrix (2x3):
    [[1 2 3]
    [4 5 6]]

   Flattened 1D Array: [1 2 3 4 5 6]

9. EXPLAIN THE OUTPUT:
   `reshape(2, 3)` changes the view of the 6 items into 2 rows of 3 items. `ravel()` unfolds them back to a single row.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Reshape arr = np.arange(1, 9) into a 4x2 matrix.
    sample = np.arange(1, 9).reshape(4, 2)
    print("4x2 Matrix:\n", sample)

11. ONE SMALL CHALLENGE:
    Reshape a 1D array of 12 elements into a 3D tensor of shape `(2, 2, 3)`.

12. COMMON MISTAKE:
    Trying to reshape into an incompatible dimension count. For example, reshaping 6 elements into `(3, 3)` gives `ValueError: cannot reshape array of size 6 into shape (3,3)`. The product of rows * columns MUST equal total element count!

13. ONE INTERVIEW QUESTION:
    Question: What does passing `-1` as one of the dimensions in `reshape()` do?
    Answer: Passing `-1` tells NumPy to automatically calculate that dimension based on the total array size (e.g. `arr.reshape(2, -1)`).

14. SUMMARY:
   `reshape()` changes row/column dimensions without altering data, while `ravel()` flattens multi-dimensional arrays to 1D.
"""

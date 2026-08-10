r"""
===============================================================================
NUMPY COMPLETE JOURNEY: 05_Array_Slicing.py
===============================================================================
Lesson 5: Array Slicing (Extracting Sub-sections of Arrays)
===============================================================================

1. TOPIC NAME:
   Array Slicing (`start:stop:step`)

2. SIMPLE EXPLANATION:
   Slicing means cutting out a group of elements from an array rather than just selecting one. 
   We use the colon `:` operator with `start:stop:step`. 
   `start` is where to begin (inclusive), `stop` is where to end (exclusive), and `step` is how many elements to jump.

3. WHY DO WE USE IT?
   Slicing is essential when you want to look at a portion of data, such as selecting the first 100 rows 
   of a dataset or cropping a specific region of an image.

4. REAL-LIFE EXAMPLE:
   Cutting a slice of bread from a loaf, or selecting Monday through Wednesday from a 7-day calendar.

5. SYNTAX:
   1D Slicing: arr[start:stop:step]
   2D Slicing: arr[row_start:row_stop, col_start:col_stop]

6. ONE EASY PROGRAM:
"""

import numpy as np

# 1D Array Slicing
data = np.array([10, 20, 30, 40, 50, 60, 70])
print("Original 1D Data:", data)
print("Elements from index 1 to 4:", data[1:5])
print("First 3 elements         :", data[:3])
print("Every 2nd element        :", data[::2])

# 2D Array Slicing
matrix = np.array([[1,  2,  3,  4],
                   [5,  6,  7,  8],
                   [9, 10, 11, 12]])

print("\nOriginal 2D Matrix:\n", matrix)
print("Top 2 rows, Left 2 columns:\n", matrix[0:2, 0:2])
print("Entire Column 1           :", matrix[:, 1])

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `data[1:5]`: Slices elements starting at index 1 up to (excluding) index 5: `[20, 30, 40, 50]`.
   - `data[:3]`: Omitting `start` defaults to index 0, giving the first 3 items: `[10, 20, 30]`.
   - `data[::2]`: Omitting `start` and `stop` steps by 2 across the full array: `[10, 30, 50, 70]`.
   - `matrix[0:2, 0:2]`: Selects row range `0:2` (rows 0 and 1) and column range `0:2` (cols 0 and 1).
   - `matrix[:, 1]`: The lone colon `:` means "select ALL rows", extracting column index 1 as a 1D vector.

8. SHOW THE OUTPUT:
   Original 1D Data: [10 20 30 40 50 60 70]
   Elements from index 1 to 4: [20 30 40 50]
   First 3 elements         : [10 20 30]
   Every 2nd element        : [10 30 50 70]

   Original 2D Matrix:
    [[ 1  2  3  4]
    [ 5  6  7  8]
    [ 9 10 11 12]]
   Top 2 rows, Left 2 columns:
    [[1 2]
    [5 6]]
   Entire Column 1           : [ 2  6 10]

9. EXPLAIN THE OUTPUT:
   The output shows sliced sub-sections extracted cleanly from both 1D and 2D arrays using index boundaries.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Given arr = np.array([1, 2, 3, 4, 5]), slice the last 3 elements.
    sample = np.array([1, 2, 3, 4, 5])
    print("Last 3 elements:", sample[-3:])

11. ONE SMALL CHALLENGE:
    Given a 3x3 matrix `grid = np.array([[10, 20, 30], [40, 50, 60], [70, 80, 90]])`, slice and print the bottom right 2x2 section.

12. COMMON MISTAKE:
    Assuming the `stop` index is included. `arr[0:3]` includes indices 0, 1, 2 only (index 3 is excluded!).

13. ONE INTERVIEW QUESTION:
    Question: How do you select all elements of an array in reverse order using slicing?
    Answer: Using step size -1: `arr[::-1]`.

14. SUMMARY:
   Slicing with `[start:stop:step]` extracts contiguous or stepped sub-sections from 1D and multi-dimensional arrays.
"""

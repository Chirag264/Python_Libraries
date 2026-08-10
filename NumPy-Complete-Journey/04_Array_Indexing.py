r"""
===============================================================================
NUMPY COMPLETE JOURNEY: 04_Array_Indexing.py
===============================================================================
Lesson 4: Array Indexing (Accessing Specific Elements in 1D and 2D Arrays)
===============================================================================

1. TOPIC NAME:
   Array Indexing (1D and 2D Element Selection)

2. SIMPLE EXPLANATION:
   Indexing means accessing a single specific item inside a NumPy array by its position number. 
   Just like in Python lists, counting starts from zero `0`. 
   For 2D matrices, we specify both the row position and column position: `array[row_index, column_index]`.

3. WHY DO WE USE IT?
   When analyzing datasets, we frequently need to grab a specific student's score, 
   a single pixel from an image, or a specific price from a financial table.

4. REAL-LIFE EXAMPLE:
   Imagine a building with floors (rows) and rooms (columns). 
   To find room 102, you go to Floor 1, Room 2 (`building[1, 2]`).

5. SYNTAX:
   1D Array: arr[index]
   2D Array: arr[row_index, col_index]

6. ONE EASY PROGRAM:
"""

import numpy as np

# 1D Array Indexing
numbers = np.array([10, 20, 30, 40, 50])
print("First Element (index 0) :", numbers[0])
print("Last Element (index -1) :", numbers[-1])

# 2D Array Indexing
grid = np.array([[1, 2, 3],
                 [4, 5, 6],
                 [7, 8, 9]])

print("\n2D Grid Matrix:\n", grid)
print("Element at Row 0, Column 1:", grid[0, 1])
print("Element at Row 2, Column 2:", grid[2, 2])

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `numbers[0]`: Selects the 1st element `10` at index position 0.
   - `numbers[-1]`: Negative indexing starts from the right end, selecting `50`.
   - `grid[0, 1]`: Selects the item at row index 0 (1st row) and column index 1 (2nd column), returning `2`.
   - `grid[2, 2]`: Selects the item at row index 2 (3rd row) and column index 2 (3rd column), returning `9`.

8. SHOW THE OUTPUT:
   First Element (index 0) : 10
   Last Element (index -1) : 50

   2D Grid Matrix:
    [[1 2 3]
    [4 5 6]
    [7 8 9]]
   Element at Row 0, Column 1: 2
   Element at Row 2, Column 2: 9

9. EXPLAIN THE OUTPUT:
   `grid[0, 1]` picks value 2 from row 0, column 1. `grid[2, 2]` picks value 9 from row 2, column 2.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Given arr = np.array([100, 200, 300, 400]), print the 3rd element.
    practice_arr = np.array([100, 200, 300, 400])
    print("3rd Element (index 2):", practice_arr[2])

11. ONE SMALL CHALLENGE:
    From the matrix `grid = np.array([[10, 20], [30, 40]])`, access and print the value `30`.

12. COMMON MISTAKE:
    Writing `grid[row][col]` instead of `grid[row, col]`. While `grid[row][col]` works, `grid[row, col]` is faster, cleaner, and standard in NumPy!

13. ONE INTERVIEW QUESTION:
    Question: How do you select the last element of the last row in a 2D NumPy array?
    Answer: Using negative indexing: `matrix[-1, -1]`.

14. SUMMARY:
   Array indexing uses 0-based integer positions `[row, column]` to read or update specific single elements.
"""

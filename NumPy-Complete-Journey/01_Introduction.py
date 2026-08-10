r"""
===============================================================================
NUMPY COMPLETE JOURNEY: 01_Introduction.py
===============================================================================
Lesson 1: Introduction to NumPy & NumPy Array (ndarray)
===============================================================================

1. TOPIC NAME:
   Introduction to NumPy & NumPy Array (ndarray)

2. SIMPLE EXPLANATION:
   NumPy stands for Numerical Python. It is a powerful Python library used for 
   working with numbers, matrices, and large datasets. It gives us a special data 
   structure called a NumPy array (ndarray) which stores numbers continuously 
   in memory. This makes calculations up to 50 times faster than normal Python lists.

3. WHY DO WE USE IT?
   Normal Python lists store items scattered across memory, which makes calculations 
   slow. NumPy arrays store numbers together in one continuous block of memory, 
   allowing your computer to process millions of numbers almost instantly.

4. REAL-LIFE EXAMPLE:
   Imagine a regular Python list is like a box filled with random toys wrapped in paper. 
   To read each toy, you must unwrap it one by one (slow!). 
   A NumPy array is like an egg tray where eggs are placed neatly in rows and columns 
   (super fast to count and organize!).

5. SYNTAX:
   import numpy as np
   my_array = np.array([list_of_numbers])

6. ONE EASY PROGRAM:
"""

import numpy as np

# Creating a simple NumPy array from a list
numbers = [10, 20, 30, 40, 50]
arr = np.array(numbers)

# Printing the array and its type
print("My NumPy Array:", arr)
print("Type of object:", type(arr))

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - Line 35 (`import numpy as np`): Imports the NumPy library and gives it a short nickname `np`.
   - Line 38 (`numbers = [10, 20, 30, 40, 50]`): Creates a standard Python list of numbers.
   - Line 39 (`arr = np.array(numbers)`): Converts the Python list into a NumPy ndarray object.
   - Line 42 (`print("My NumPy Array:", arr)`): Prints the NumPy array to the console.
   - Line 43 (`print("Type of object:", type(arr))`): Shows that the object is of type `numpy.ndarray`.

8. SHOW THE OUTPUT:
   My NumPy Array: [10 20 30 40 50]
   Type of object: <class 'numpy.ndarray'>

9. EXPLAIN THE OUTPUT:
   The printed array shows numbers separated by spaces without commas `[10 20 30 40 50]`. 
   This space separation is the signature visual style of NumPy arrays.

10. ONE SMALL PRACTICE PROGRAM:
    # Create a NumPy array with numbers [1, 2, 3, 4] and print it.
    practice_arr = np.array([1, 2, 3, 4])
    print("Practice Array:", practice_arr)

11. ONE SMALL CHALLENGE:
    Convert a Python list containing decimal values `[1.5, 2.5, 3.5]` into a NumPy array and print its type.

12. COMMON MISTAKE:
    Forgetting to import numpy before using it (`NameError: name 'np' is not defined`). Always write `import numpy as np` at the top.

13. ONE INTERVIEW QUESTION:
    Question: Why is a NumPy array faster than a Python list?
    Answer: NumPy arrays store data of the same type in continuous memory locations, avoiding pointer overhead and dynamic type checking during calculations.

14. SUMMARY:
    NumPy provides the `ndarray` object which stores numbers in contiguous memory for high-speed mathematical operations.
"""

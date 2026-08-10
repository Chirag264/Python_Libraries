r"""
===============================================================================
NUMPY COMPLETE JOURNEY: 02_Creating_Array.py
===============================================================================
Lesson 2: Different Ways to Create NumPy Arrays
===============================================================================

1. TOPIC NAME:
   Array Creation Functions (`np.zeros`, `np.ones`, `np.arange`, `np.linspace`)

2. SIMPLE EXPLANATION:
   Instead of typing long lists manually, NumPy gives us handy built-in functions 
   to create arrays automatically. We can create arrays filled with zeros, ones, 
   a range of sequential numbers, or evenly spaced decimal values in just one line of code.

3. WHY DO WE USE IT?
   When training machine learning models or setting up data grids, we often need 
   blank arrays (zeros), starting weights (ones), or equal spacing vectors. 
   These functions save time and prevent manual typing errors.

4. REAL-LIFE EXAMPLE:
   - `np.zeros`: An empty graph sheet where all points are currently 0.
   - `np.ones`: A scoreboard initialized with 1 point for every player.
   - `np.arange`: A standard 30-centimeter ruler with marks every 1 cm.
   - `np.linspace`: Dividing a 10-meter rope into 5 equal sections.

5. SYNTAX:
   np.zeros(size)
   np.ones(size)
   np.arange(start, stop, step)
   np.linspace(start, stop, number_of_items)

6. ONE EASY PROGRAM:
"""

import numpy as np

# 1. Create an array filled with Zeros
zeros_array = np.zeros(4)
print("Zeros Array:", zeros_array)

# 2. Create an array filled with Ones
ones_array = np.ones(3)
print("Ones Array:", ones_array)

# 3. Create a range of numbers from 1 to 10 with step size 2
range_array = np.arange(1, 10, 2)
print("Arange Array:", range_array)

# 4. Create 5 evenly spaced numbers between 0 and 1
linspace_array = np.linspace(0, 1, 5)
print("Linspace Array:", linspace_array)

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `np.zeros(4)`: Creates a 1D array of 4 elements, all initialized to `0.0`.
   - `np.ones(3)`: Creates a 1D array of 3 elements, all initialized to `1.0`.
   - `np.arange(1, 10, 2)`: Generates numbers starting from 1 up to (excluding) 10, jumping by 2: `[1, 3, 5, 7, 9]`.
   - `np.linspace(0, 1, 5)`: Generates exactly 5 numbers evenly spaced between 0 and 1: `[0.0, 0.25, 0.5, 0.75, 1.0]`.

8. SHOW THE OUTPUT:
   Zeros Array: [0. 0. 0. 0.]
   Ones Array: [1. 1. 1.]
   Arange Array: [1 3 5 7 9]
   Linspace Array: [0.   0.25 0.5  0.75 1.  ]

9. EXPLAIN THE OUTPUT:
   `zeros` and `ones` default to float values (`0.`, `1.`). `arange` excludes the stop number 10. `linspace` includes both start 0 and end 1.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Create an array of even numbers from 2 to 20 using np.arange().
    even_numbers = np.arange(2, 21, 2)
    print("Even Numbers 2 to 20:", even_numbers)

11. ONE SMALL CHALLENGE:
    Create an array of 4 numbers evenly spaced between 10 and 20 using `np.linspace()`.

12. COMMON MISTAKE:
    Confusing `arange` and `linspace`. Remember: `arange` takes a STEP size, while `linspace` takes the NUMBER OF ITEMS you want.

13. ONE INTERVIEW QUESTION:
    Question: What is the main difference between `np.arange()` and `np.linspace()`?
    Answer: `np.arange(start, stop, step)` specifies the step interval and excludes the stop value, while `np.linspace(start, stop, num)` specifies the total count of numbers and includes the stop value.

14. SUMMARY:
    `np.zeros`, `np.ones`, `np.arange`, and `np.linspace` are standard array constructors for generating initialized arrays quickly.
"""

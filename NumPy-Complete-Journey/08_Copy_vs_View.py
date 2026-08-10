r"""
===============================================================================
NUMPY COMPLETE JOURNEY: 08_Copy_vs_View.py
===============================================================================
Lesson 8: Copy vs View (Understanding Memory Sharing in NumPy)
===============================================================================

1. TOPIC NAME:
   Array View vs Array Copy (`copy()`)

2. SIMPLE EXPLANATION:
   A **View** is just another window pointing to the SAME original memory location. 
   Modifying a View WILL change the original array. 
   A **Copy** creates a brand new independent array in memory. Modifying a Copy will NOT affect the original array.

3. WHY DO WE USE IT?
   Views save computer RAM because they don't duplicate data. 
   However, when you want to modify a slice of data safely without corrupting your original dataset, 
   you MUST explicitly create a `.copy()`.

4. REAL-LIFE EXAMPLE:
   - **View**: A mirror reflection of yourself. If you put on a hat, the reflection changes!
   - **Copy**: A printed photograph of yourself. Drawing a hat on the photo does not change your real face.

5. SYNTAX:
   view_array = original_array[slice]
   copy_array = original_array.copy()

6. ONE EASY PROGRAM:
"""

import numpy as np

# Original Array
original = np.array([10, 20, 30, 40])

# 1. Creating a VIEW via slicing
view_arr = original[0:2]
view_arr[0] = 999  # Mutating the view!

print("After modifying VIEW:")
print("View Array    :", view_arr)
print("Original Array:", original)  # Original changed!

# 2. Creating an independent COPY
fresh_original = np.array([10, 20, 30, 40])
copy_arr = fresh_original.copy()
copy_arr[0] = 777  # Mutating the copy!

print("\nAfter modifying COPY:")
print("Copy Array    :", copy_arr)
print("Original Array:", fresh_original)  # Original unchanged!

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `view_arr = original[0:2]`: Slicing returns a View sharing memory with `original`.
   - `view_arr[0] = 999`: Mutating index 0 of `view_arr` also changes index 0 of `original`.
   - `copy_arr = fresh_original.copy()`: `.copy()` allocates brand new independent memory.
   - `copy_arr[0] = 777`: Mutating `copy_arr` leaves `fresh_original` untouched.

8. SHOW THE OUTPUT:
   After modifying VIEW:
   View Array    : [999  20]
   Original Array: [999  20  30  40]

   After modifying COPY:
   Copy Array    : [777  20  30  40]
   Original Array: [10 20 30 40]

9. EXPLAIN THE OUTPUT:
   Modifying `view_arr` changed `original` to `[999, 20, 30, 40]`. Modifying `copy_arr` left `fresh_original` unchanged as `[10, 20, 30, 40]`.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Check if slice `sub = arr[1:3]` owns its data by checking `sub.base is not None`.
    arr = np.array([1, 2, 3, 4])
    sub = arr[1:3]
    print("Is 'sub' a View?", sub.base is not None)

11. ONE SMALL CHALLENGE:
    Create an array `a = np.array([5, 10, 15])`, make a copy `b = a.copy()`, change `b[1] = 50`, and verify that `a[1]` is still `10`.

12. COMMON MISTAKE:
    Assuming NumPy slicing creates an independent copy like Python lists do. Remember: NumPy slicing creates a View!

13. ONE INTERVIEW QUESTION:
    Question: How can you check whether a NumPy array owns its memory or is just a view?
    Answer: By checking `arr.base`. If `arr.base` is `None`, it owns its data (Copy). If `arr.base` points to another object, it is a View.

14. SUMMARY:
   Slices create Views (shared memory), while `.copy()` creates an independent array copy in RAM.
"""

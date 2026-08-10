r"""
===============================================================================
NUMPY COMPLETE JOURNEY: 10_Random.py
===============================================================================
Lesson 10: Generating Random Numbers (np.random.default_rng)
===============================================================================

1. TOPIC NAME:
   Random Number Generation (`default_rng`, `integers`, `random`, `normal`, `shuffle`)

2. SIMPLE EXPLANATION:
   NumPy provides random number generators to generate synthetic datasets, 
   simulate real-world randomness, and initialize neural network weights. 
   We use `rng = np.random.default_rng(seed=42)` to generate reproducible random numbers.

3. WHY DO WE USE IT?
   Machine learning requires initializing random weights before training, 
   shuffling data batches, and sampling random points for simulations.

4. REAL-LIFE EXAMPLE:
   - `integers`: Rolling a 6-sided die 10 times.
   - `random`: Spinning a wheel to get random decimals between 0.0 and 1.0.
   - `normal`: Measuring student heights in a school (bell-curve distribution).
   - `shuffle`: Shuffling a deck of playing cards.

5. SYNTAX:
   rng = np.random.default_rng(seed)
   rng.integers(low, high, size)
   rng.random(size)
   rng.normal(loc, scale, size)
   rng.shuffle(arr)

6. ONE EASY PROGRAM:
"""

import numpy as np

# 1. Create a reproducible random generator with seed=42
rng = np.random.default_rng(seed=42)

# 2. Random Integers (Dice rolls: 1 to 6)
dice_rolls = rng.integers(low=1, high=7, size=5)
print("5 Dice Rolls (integers 1 to 6):", dice_rolls)

# 3. Random Decimals between 0.0 and 1.0
decimals = rng.random(size=3)
print("3 Random Decimals (0 to 1)    :", np.round(decimals, 3))

# 4. Gaussian Normal Distribution (mean=0, std=1)
gaussian_values = rng.normal(loc=0.0, scale=1.0, size=4)
print("4 Gaussian Normal Values      :", np.round(gaussian_values, 2))

# 5. Shuffle an array in-place
cards = np.array([1, 2, 3, 4, 5])
rng.shuffle(cards)
print("Shuffled Cards                :", cards)

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `rng = np.random.default_rng(seed=42)`: Sets up modern random generator with seed 42 (reproducible results).
   - `rng.integers(1, 7, size=5)`: Generates 5 random integers from 1 up to (excluding) 7.
   - `rng.random(size=3)`: Generates 3 float numbers uniformly spaced between 0.0 and 1.0.
   - `rng.normal(loc=0.0, scale=1.0, size=4)`: Generates 4 values following Gaussian Bell-Curve distribution.
   - `rng.shuffle(cards)`: Randomly reorders array `cards` in-place.

8. SHOW THE OUTPUT:
   5 Dice Rolls (integers 1 to 6): [1 6 4 4 5]
   3 Random Decimals (0 to 1)    : [0.774 0.864 0.174]
   4 Gaussian Normal Values      : [ 1.15 -0.63  0.37  0.2 ]
   Shuffled Cards                : [2 5 1 4 3]

9. EXPLAIN THE OUTPUT:
   The printed outputs are randomly generated numbers and shuffled card positions. Because `seed=42` was set, running this script again produces the exact same sequence.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Generate 3 random integers between 10 and 50 using default_rng().
    rng = np.random.default_rng(42)
    sample = rng.integers(10, 51, size=3)
    print("Random integers 10 to 50:", sample)

11. ONE SMALL CHALLENGE:
    Generate a 2x3 matrix of random floats between 0 and 1 using `rng.random((2, 3))`.

12. COMMON MISTAKE:
    Using legacy functions like `np.random.seed()` or `np.random.randint()`. NumPy modern best practice is using `np.random.default_rng()`.

13. ONE INTERVIEW QUESTION:
    Question: Why do we use a random `seed` (e.g. `seed=42`) in machine learning experiments?
    Answer: Setting a seed guarantees reproducibility, ensuring that random data splits and weight initializations produce identical results every time the experiment runs.

14. SUMMARY:
   `default_rng()` provides modern functions (`integers`, `random`, `normal`, `shuffle`) for generating pseudo-random data.
"""

r"""
===============================================================================
NUMPY COMPLETE JOURNEY: 11_Statistics.py
===============================================================================
Lesson 11: Statistical Analysis (mean, median, std, min, max, axis)
===============================================================================

1. TOPIC NAME:
   Statistical Calculations (`mean`, `median`, `std`, `min`, `max`, `axis`)

2. SIMPLE EXPLANATION:
   NumPy makes statistical analysis easy. We can calculate the average (`mean`), 
   middle value (`median`), spread (`std`), minimum (`min`), and maximum (`max`) 
   for an entire array or across rows and columns using the `axis` parameter.

3. WHY DO WE USE IT?
   Data analysis and machine learning models rely on statistics to summarize datasets, 
   detect anomalies, and normalize numerical feature distributions.

4. REAL-LIFE EXAMPLE:
   Finding the average score of students in an exam, or finding the hottest temperature recorded in a city over a month.

5. SYNTAX:
   np.mean(arr, axis=None)
   np.median(arr, axis=None)
   np.std(arr, axis=None)
   np.min(arr, axis=None)
   np.max(arr, axis=None)

6. ONE EASY PROGRAM:
"""

import numpy as np

# Student marks across 3 subjects for 2 students
# Row 0: Student A [80, 90, 70]
# Row 1: Student B [60, 50, 70]
marks = np.array([[80, 90, 70],
                  [60, 50, 70]], dtype=np.float64)

print("Marks Matrix:\n", marks)
print("Overall Mean Score:", np.mean(marks))
print("Minimum Mark      :", np.min(marks))
print("Maximum Mark      :", np.max(marks))
print("Standard Deviation:", np.round(np.std(marks), 2))

# Calculating per-student average (across rows: axis=1)
student_averages = np.mean(marks, axis=1)
print("\nPer-Student Averages (axis=1):", student_averages)

# Calculating per-subject average (across columns: axis=0)
subject_averages = np.mean(marks, axis=0)
print("Per-Subject Averages (axis=0):", subject_averages)

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `np.mean(marks)`: Computes average of all 6 numbers in the matrix `(80+90+70+60+50+70)/6 = 70.0`.
   - `np.min(marks)` / `np.max(marks)`: Returns lowest (`50`) and highest (`90`) values.
   - `np.std(marks)`: Computes standard deviation measuring data spread.
   - `np.mean(marks, axis=1)`: Collapses columns across rows to give average mark for Student A (`80.0`) and Student B (`60.0`).
   - `np.mean(marks, axis=0)`: Collapses rows down columns to give subject averages: `[70.0, 70.0, 70.0]`.

8. SHOW THE OUTPUT:
   Marks Matrix:
    [[80. 90. 70.]
    [60. 50. 70.]]
   Overall Mean Score: 70.0
   Minimum Mark      : 50.0
   Maximum Mark      : 90.0
   Standard Deviation: 12.91

   Per-Student Averages (axis=1): [80. 60.]
   Per-Subject Averages (axis=0): [70. 70. 70.]

9. EXPLAIN THE OUTPUT:
   `axis=1` averages across rows (per-student), while `axis=0` averages down columns (per-subject).

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Calculate mean and median for data = np.array([10, 20, 30, 40, 100]).
    data = np.array([10, 20, 30, 40, 100])
    print("Mean  :", np.mean(data))
    print("Median:", np.median(data))

11. ONE SMALL CHALLENGE:
    Given `scores = np.array([[10, 20], [30, 40]])`, find the column-wise maximum using `axis=0`.

12. COMMON MISTAKE:
    Confusing `axis=0` and `axis=1`. Remember: `axis=0` operates down columns (vertical), and `axis=1` operates across rows (horizontal).

13. ONE INTERVIEW QUESTION:
    Question: Why is `median` preferred over `mean` when a dataset has extreme outliers?
    Answer: `mean` is sensitive to extreme outlier values, whereas `median` measures the middle physical rank order and remains robust against outliers.

14. SUMMARY:
   `mean`, `median`, `std`, `min`, and `max` summarize array metrics overall or along specific `axis` dimensions.
"""

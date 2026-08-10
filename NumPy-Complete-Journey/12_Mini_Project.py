r"""
===============================================================================
NUMPY COMPLETE JOURNEY: 12_Mini_Project.py
===============================================================================
Lesson 12: Hands-On Capstone Projects (Student Performance & Weather Analytics)
===============================================================================

1. TOPIC NAME:
   Capstone Mini Projects (Combining Array Creation, Slicing, Math & Statistics)

2. SIMPLE EXPLANATION:
   In this final lesson, we combine all the NumPy concepts learned so far 
   (array creation, slicing, element-wise math, statistical metrics, and boolean filtering) 
   into two practical real-life mini projects.

3. WHY DO WE USE IT?
   Building mini projects bridges the gap between learning individual syntax rules 
   and applying them to solve practical Data Science problems.

4. REAL-LIFE EXAMPLE:
   - Project 1: School Administrator processing student exam performance across multiple subjects.
   - Project 2: Meteorologist analyzing weekly city temperatures, converting units, and detecting heatwaves.

5. SYNTAX:
   Combined NumPy workflows using `np.array`, `np.mean`, `np.max`, `np.where`.

6. ONE EASY PROGRAM:
"""

import numpy as np

print("=================================================================")
print("  PROJECT 1: STUDENT PERFORMANCE ANALYZER")
print("=================================================================")

# 4 Students x 3 Subjects (Math, Science, English)
student_scores = np.array([[85, 90, 78],
                           [60, 55, 65],
                           [95, 98, 92],
                           [70, 75, 80]], dtype=np.float64)

# 1. Average score for each student
student_means = np.mean(student_scores, axis=1)
print("Student Scores Matrix:\n", student_scores)
print("\n1. Average Score per Student:", student_means)

# 2. Identify Top Performing Student
top_student_id = np.argmax(student_means) + 1
print(f"2. Top Performer             : Student #{top_student_id} (Avg: {np.max(student_means):.2f})")

# 3. Pass/Fail Status (Pass if average >= 70)
status = np.where(student_means >= 70, "PASS", "FAIL")
print("3. Pass/Fail Status          :", status)


print("\n=================================================================")
print("  PROJECT 2: WEATHER STATION TEMPERATURE TRACKER")
print("=================================================================")

# Weekly temperature readings in Celsius for 7 days
temps_celsius = np.array([22.0, 25.5, 31.0, 18.5, 29.0, 33.5, 26.0], dtype=np.float64)
print("Weekly Temperatures (C):", temps_celsius)

# 1. Convert Celsius to Fahrenheit: F = C * 1.8 + 32
temps_fahrenheit = temps_celsius * 1.8 + 32.0
print("Weekly Temperatures (F):", np.round(temps_fahrenheit, 1))

# 2. Find Weekly Max and Min Temperatures
print(f"\n1. Maximum Temperature  : {np.max(temps_celsius)} C")
print(f"2. Minimum Temperature  : {np.min(temps_celsius)} C")

# 3. Identify Heatwave Days (> 30 C)
heatwave_mask = temps_celsius > 30.0
print("3. Heatwave Days (> 30 C):", temps_celsius[heatwave_mask])

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `student_scores = np.array(...)`: Creates a 4x3 matrix of student grades.
   - `np.mean(student_scores, axis=1)`: Computes the average score per student across columns.
   - `np.argmax(student_means)`: Finds the index of the highest average score.
   - `np.where(student_means >= 70, "PASS", "FAIL")`: Assigns PASS/FAIL status based on 70 threshold.
   - `temps_celsius * 1.8 + 32.0`: Converts all temperatures to Fahrenheit in a single vectorized calculation.
   - `temps_celsius[heatwave_mask]`: Uses boolean masking to filter and extract temperatures strictly above 30°C.

8. SHOW THE OUTPUT:
   =================================================================
     PROJECT 1: STUDENT PERFORMANCE ANALYZER
   =================================================================
   Student Scores Matrix:
    [[85. 90. 78.]
    [60. 55. 65.]
    [95. 98. 92.]
    [70. 75. 80.]]

   1. Average Score per Student: [84.33333333 60.         95.         75.        ]
   2. Top Performer             : Student #3 (Avg: 95.00)
   3. Pass/Fail Status          : ['PASS' 'FAIL' 'PASS' 'PASS']

   =================================================================
     PROJECT 2: WEATHER STATION TEMPERATURE TRACKER
   =================================================================
   Weekly Temperatures (°C): [22.  25.5 31.  18.5 29.  33.5 26. ]
   Weekly Temperatures (°F): [71.6 77.9 87.8 65.3 84.2 92.3 78.8]

   1. Maximum Temperature  : 33.5°C
   2. Minimum Temperature  : 18.5°C
   3. Heatwave Days (> 30°C): [31.  33.5]

9. EXPLAIN THE OUTPUT:
   Project 1 computes student averages and identifies Student #3 as top performer (95.0 avg) with 3 PASSes and 1 FAIL. 
   Project 2 converts temperatures to Fahrenheit and identifies 31.0°C and 33.5°C as heatwave days.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Given sales = np.array([100, 250, 80, 300]), find sales > 150.
    sales = np.array([100, 250, 80, 300])
    high_sales = sales[sales > 150]
    print("Sales > 150:", high_sales)

11. ONE SMALL CHALLENGE:
    Create a dataset of 5 daily store revenues and calculate the total revenue using `np.sum()`.

12. COMMON MISTAKE:
    Forgetting to specify `axis=1` when calculating row-wise averages in multi-dimensional matrices.

13. ONE INTERVIEW QUESTION:
    Question: How does boolean masking work in NumPy when filtering data?
    Answer: A boolean expression evaluates to True/False for every element, returning a boolean mask array of the same shape. Passing this mask to `arr[mask]` filters and extracts only elements corresponding to True.

14. SUMMARY:
   Combining array creation, slicing, vector arithmetic, statistics, and boolean masking enables powerful data analytics pipelines.
"""

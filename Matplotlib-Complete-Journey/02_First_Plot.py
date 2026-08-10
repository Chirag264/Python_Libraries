r"""
===============================================================================
MATPLOTLIB COMPLETE JOURNEY: 02_First_Plot.py
===============================================================================
Lesson 2: Creating Your First X-Y Line Plot
===============================================================================

1. TOPIC NAME:
   Basic Line Plotting (`plt.plot()`, `plt.xlabel()`, `plt.ylabel()`, `plt.title()`)

2. SIMPLE EXPLANATION:
   A line plot connects data points on a 2D grid with straight lines. 
   We pass X coordinates and Y coordinates to `plt.plot(x, y)`. 
   We label axes using `plt.xlabel()` and `plt.ylabel()`, and set a main heading using `plt.title()`.

3. WHY DO WE USE IT?
   Line plots are ideal for visualizing continuous data over time, 
   such as daily temperatures, stock prices, or weekly study hours.

4. REAL-LIFE EXAMPLE:
   Plotting hours studied (X-axis) against exam scores achieved (Y-axis).

5. SYNTAX:
   plt.plot(x_values, y_values)
   plt.xlabel('X Label')
   plt.ylabel('Y Label')
   plt.title('Plot Title')

6. ONE EASY PROGRAM:
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

# Dataset: Hours Studied vs Exam Score
hours_studied = [1, 2, 3, 4, 5]
exam_scores = [50, 60, 75, 85, 95]

# Create plot
plt.figure()
plt.plot(hours_studied, exam_scores)

# Add titles and axis labels
plt.title("Study Hours vs Exam Scores")
plt.xlabel("Hours Studied")
plt.ylabel("Exam Score (%)")

# Save figure
plt.savefig("02_first_plot.png")
plt.close()

print("First plot successfully generated and saved as '02_first_plot.png'!")

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `hours_studied` & `exam_scores`: Lists representing X and Y dataset coordinates.
   - `plt.plot(hours_studied, exam_scores)`: Draws line connecting points `(1,50)`, `(2,60)`, `(3,75)`, `(4,85)`, `(5,95)`.
   - `plt.title("...")`: Sets heading text at top of chart.
   - `plt.xlabel("...")` & `plt.ylabel("...")`: Adds descriptive labels to horizontal X-axis and vertical Y-axis.

8. SHOW THE OUTPUT:
   First plot successfully generated and saved as '02_first_plot.png'!

9. EXPLAIN THE OUTPUT:
   The chart shows a steady upward trend demonstrating that as study hours increase, exam scores increase.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Plot temperature over 3 days: x=[1, 2, 3], y=[25, 30, 28].
    plt.figure()
    plt.plot([1, 2, 3], [25, 30, 28])
    plt.title("Daily Temp Trend")
    plt.savefig("daily_temp.png")
    plt.close()
    print("Practice plot saved!")

11. ONE SMALL CHALLENGE:
    Create a line plot with 4 points representing company quarterly sales ($10k, $15k, $12k, $18k).

12. COMMON MISTAKE:
    Passing X and Y lists of different lengths to `plt.plot(x, y)` (`ValueError: x and y must have same first dimension`).

13. ONE INTERVIEW QUESTION:
    Question: What happens if you pass only a single list of numbers to `plt.plot(y)` without specifying X values?
    Answer: Matplotlib automatically generates X values as zero-based index positions `[0, 1, 2, ..., N-1]`.

14. SUMMARY:
   `plt.plot(x, y)` draws line charts decorated with `plt.title()`, `plt.xlabel()`, and `plt.ylabel()`.
"""

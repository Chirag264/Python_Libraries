r"""
===============================================================================
MATPLOTLIB COMPLETE JOURNEY: 09_Box_Plot.py
===============================================================================
Lesson 9: Visualizing Data Summary & Outliers with Box Plots (plt.boxplot)
===============================================================================

1. TOPIC NAME:
   Box Plots (`plt.boxplot()`, Quartiles Q1/Q2/Q3, Outliers)

2. SIMPLE EXPLANATION:
   A Box Plot (Box-and-Whisker plot) summarizes a dataset's distribution using 5 key metrics: 
   Minimum, 1st Quartile (Q1 25%), Median (Q2 50%), 3rd Quartile (Q3 75%), and Maximum. 
   Any extreme values beyond the "whiskers" are displayed as individual dots called **outliers**.

3. WHY DO WE USE IT?
   Box plots are the gold standard in exploratory data analysis for detecting outliers 
   and comparing distributions across categories.

4. REAL-LIFE EXAMPLE:
   Comparing salary distributions across different companies to spot extreme high/low outlier salaries.

5. SYNTAX:
   plt.boxplot(data, patch_artist=True)

6. ONE EASY PROGRAM:
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

# Salary Dataset (in $1000s) with 2 extreme high outliers (150, 160)
salaries = [45, 48, 50, 52, 55, 58, 60, 62, 65, 68, 70, 150, 160]

plt.figure(figsize=(6, 5))
plt.boxplot(salaries, patch_artist=True, boxprops=dict(facecolor='lightblue'))

plt.title("Employee Salary Distribution & Outlier Detection")
plt.ylabel("Salary ($1000s)")

plt.savefig("09_box_plot.png")
plt.close()

print("Box plot saved as '09_box_plot.png'!")

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `salaries`: Salary dataset containing normal values (45-70) and 2 outliers (150, 160).
   - `plt.boxplot(salaries, patch_artist=True, ...)`: Generates a box-and-whisker plot and colors the central box light blue.

8. SHOW THE OUTPUT:
   Box plot saved as '09_box_plot.png'!

9. EXPLAIN THE OUTPUT:
   The central box represents the middle 50% of salaries (Q1 to Q3), the orange line inside marks the Median (~58k), and the top dots mark the 2 extreme outliers ($150k and $160k).

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Plot side-by-side boxplots for Class A vs Class B scores.
    class_a = [50, 60, 70, 80, 90]
    class_b = [30, 40, 50, 60, 70]
    plt.figure()
    plt.boxplot([class_a, class_b], tick_labels=['Class A', 'Class B'])
    plt.savefig("class_comparison_box.png")
    plt.close()
    print("Practice side-by-side boxplot saved!")

11. ONE SMALL CHALLENGE:
    Create a horizontal box plot using `vert=False` in `plt.boxplot()`.

12. COMMON MISTAKE:
    Confusing the median (middle line inside the box) with the mean. A box plot explicitly shows the median.

13. ONE INTERVIEW QUESTION:
    Question: How does a Box Plot define an Outlier?
    Answer: Outliers are values that fall more than $1.5 \times \text{IQR}$ below Q1 or above Q3, where Interquartile Range $\text{IQR} = Q3 - Q1$.

14. SUMMARY:
   `plt.boxplot()` summarizes dataset distributions (Q1, Median, Q3) and highlights data outliers.
"""

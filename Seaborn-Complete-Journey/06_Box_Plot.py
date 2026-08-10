r"""
===============================================================================
SEABORN COMPLETE JOURNEY: 06_Box_Plot.py
===============================================================================
Lesson 6: Categorical Box Plots & Outlier Detection (sns.boxplot)
===============================================================================

1. TOPIC NAME:
   Categorical Box Plots (`sns.boxplot()`, `hue`, `palette`)

2. SIMPLE EXPLANATION:
   `sns.boxplot()` displays numerical distributions across categorical groups. 
   It draws boxes showing the 25th percentile (Q1), Median (Q2), and 75th percentile (Q3), 
   along with whiskers and individual dot points for outliers.

3. WHY DO WE USE IT?
   To compare feature distributions and identify extreme outliers across categories 
   (e.g., Salary distributions across different Departments).

4. REAL-LIFE EXAMPLE:
   Comparing exam score spreads between Class A, Class B, and Class C.

5. SYNTAX:
   sns.boxplot(data=df, x='Category_Col', y='Numeric_Col', hue='Sub_Category', palette='Set2')

6. ONE EASY PROGRAM:
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

sns.set_theme(style='whitegrid')

# Salary Dataset across Departments
data = {
    'Department': ['HR', 'HR', 'HR', 'IT', 'IT', 'IT', 'IT', 'Sales', 'Sales', 'Sales'],
    'Salary': [48000, 52000, 55000, 75000, 82000, 88000, 150000, 60000, 65000, 70000],  # 150k is an outlier in IT!
    'Gender': ['F', 'M', 'F', 'M', 'F', 'M', 'F', 'M', 'F', 'M']
}
df = pd.DataFrame(data)

plt.figure(figsize=(7, 4.5))

# Categorical Box plot
sns.boxplot(data=df, x='Department', y='Salary', hue='Gender', palette='Set3')

plt.title("Salary Distribution by Department & Gender (with Outlier)")
plt.ylabel("Salary ($)")

plt.savefig("06_box_plot.png", bbox_inches='tight')
plt.close()

print("Box plot saved as '06_box_plot.png'!")

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `sns.boxplot(data=df, x='Department', y='Salary', hue='Gender')`: Plots salary box plots for each Department, split by Gender.
   - `palette='Set3'`: Applies qualitative color palette.

8. SHOW THE OUTPUT:
   Box plot saved as '06_box_plot.png'!

9. EXPLAIN THE OUTPUT:
   IT exhibits higher overall salaries than HR and Sales, and the $150k IT salary is clearly flagged as an outlier diamond/dot point above the top whisker.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Horizontal boxplot by swapping x and y.
    plt.figure()
    sns.boxplot(data=df, x='Salary', y='Department', palette='Pastel1')
    plt.savefig("horizontal_boxplot.png", bbox_inches='tight')
    plt.close()
    print("Practice horizontal box plot saved!")

11. ONE SMALL CHALLENGE:
    Create a box plot showing Total Bill distributions across Days of the week in a restaurant dataset.

12. COMMON MISTAKE:
    Passing a continuous numerical column to `x` instead of a categorical column, which creates dozens of tiny squished boxes.

13. ONE INTERVIEW QUESTION:
    Question: What are the 5 numbers summarized by a Seaborn boxplot?
    Answer: Minimum whisker boundary, 1st Quartile (Q1 25%), Median (Q2 50%), 3rd Quartile (Q3 75%), and Maximum whisker boundary.

14. SUMMARY:
   `sns.boxplot()` visualizes 5-number statistical summaries and highlights outliers across categorical groups.
"""

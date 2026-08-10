r"""
===============================================================================
SEABORN COMPLETE JOURNEY: 03_Bar_Plot.py
===============================================================================
Lesson 3: Categorical Bar Plots with Statistical Aggregations (sns.barplot)
===============================================================================

1. TOPIC NAME:
   Bar Plots with Statistical Estimation (`sns.barplot()`, `estimator`, `hue`, `palette`)

2. SIMPLE EXPLANATION:
   Unlike standard Matplotlib bar charts that plot raw numbers, `sns.barplot()` 
   automatically calculates statistical metrics (like the `mean` or `sum`) for 
   categorical groups and draws black error bar lines representing confidence intervals.

3. WHY DO WE USE IT?
   Comparing mean metrics across groups (e.g. Average Salary per Department, Average Spend per Region).

4. REAL-LIFE EXAMPLE:
   Comparing average ticket sales across Movie Genres (Action, Comedy, Sci-Fi).

5. SYNTAX:
   sns.barplot(data=df, x='Category_Col', y='Numeric_Col', hue='Sub_Category', palette='Set2')

6. ONE EASY PROGRAM:
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

sns.set_theme(style='whitegrid')

# Restaurant Bill Dataset
data = {
    'Day': ['Thur', 'Thur', 'Fri', 'Fri', 'Sat', 'Sat', 'Sun', 'Sun'],
    'Time': ['Lunch', 'Dinner', 'Lunch', 'Dinner', 'Dinner', 'Dinner', 'Dinner', 'Dinner'],
    'Total_Bill': [18.5, 22.0, 16.0, 25.5, 35.0, 42.0, 38.0, 45.0]
}
df = pd.DataFrame(data)

plt.figure(figsize=(7, 4))

# Bar plot calculating average Total_Bill per Day, split by Time
sns.barplot(data=df, x='Day', y='Total_Bill', hue='Time', palette='Blues')

plt.title("Average Restaurant Bill per Day by Meal Time")
plt.savefig("03_bar_plot.png", bbox_inches='tight')
plt.close()

print("Bar plot saved as '03_bar_plot.png'!")

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `sns.barplot(data=df, x='Day', y='Total_Bill', hue='Time', palette='Blues')`: Groups data by `Day` and `Time`, automatically calculates average `Total_Bill` per group, and plots color-coded bars.
   - `hue='Time'`: Sub-divides bars into Lunch vs Dinner categories.
   - `palette='Blues'`: Applies built-in sequential blue color palette.

8. SHOW THE OUTPUT:
   Bar plot saved as '03_bar_plot.png'!

9. EXPLAIN THE OUTPUT:
   The chart shows that Dinner bills on Saturday and Sunday are significantly higher than Lunch bills on Thursday and Friday.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Bar plot calculating total sum using estimator='sum'.
    plt.figure()
    sns.barplot(data=df, x='Day', y='Total_Bill', estimator='sum', errorbar=None)
    plt.savefig("sum_barplot.png", bbox_inches='tight')
    plt.close()
    print("Practice sum bar plot saved!")

11. ONE SMALL CHALLENGE:
    Create a bar plot showing average salary across 3 departments with `palette='Set1'`.

12. COMMON MISTAKE:
    Confusing `sns.barplot()` with `sns.countplot()`. `barplot()` aggregates a numerical column (`y='Total_Bill'`), whereas `countplot()` simply counts row frequencies.

13. ONE INTERVIEW QUESTION:
    Question: What do the black vertical lines on top of bars in `sns.barplot()` represent?
    Answer: They represent error bars showing the 95% confidence interval or standard error around the estimated mean.

14. SUMMARY:
   `sns.barplot()` calculates and plots aggregated group statistics (mean, sum) with confidence interval error bars.
"""

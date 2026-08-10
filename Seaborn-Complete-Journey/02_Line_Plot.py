r"""
===============================================================================
SEABORN COMPLETE JOURNEY: 02_Line_Plot.py
===============================================================================
Lesson 2: Line Plots & Category Splitting (sns.lineplot, hue, style)
===============================================================================

1. TOPIC NAME:
   Line Plots with Category Grouping (`sns.lineplot()`, `hue`, `style`, `markers`)

2. SIMPLE EXPLANATION:
   `sns.lineplot()` draws line charts and automatically computes confidence interval 
   shading bands when multiple measurements exist for the same X value. 
   We can split lines by categories using `hue='Category_Col'` and `style='Category_Col'`.

3. WHY DO WE USE IT?
   Tracking metrics over time across different groups (e.g., Comparing daily sales trends 
   for Store A vs Store B).

4. REAL-LIFE EXAMPLE:
   Plotting temperature over 7 days for 3 different cities on the same graph with color legend mapping.

5. SYNTAX:
   sns.lineplot(data=df, x='X_Col', y='Y_Col', hue='Category_Col', style='Category_Col', markers=True)

6. ONE EASY PROGRAM:
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

sns.set_theme(style='whitegrid')

# Dataset: Store Revenue over 4 Quarters
data = {
    'Quarter': ['Q1', 'Q2', 'Q3', 'Q4', 'Q1', 'Q2', 'Q3', 'Q4'],
    'Store': ['Store_A', 'Store_A', 'Store_A', 'Store_A', 'Store_B', 'Store_B', 'Store_B', 'Store_B'],
    'Revenue': [100, 150, 180, 220, 80, 120, 160, 240]
}
df = pd.DataFrame(data)

plt.figure(figsize=(7, 4))

# Line plot split by Store category using hue
sns.lineplot(data=df, x='Quarter', y='Revenue', hue='Store', style='Store', markers=True, linewidth=2)

plt.title("Quarterly Revenue Comparison (Store A vs Store B)")
plt.savefig("02_line_plot.png", bbox_inches='tight')
plt.close()

print("Line plot saved as '02_line_plot.png'!")

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `sns.lineplot(data=df, x='Quarter', y='Revenue', hue='Store', style='Store', markers=True)`: Plots Revenue against Quarter, drawing separate colored lines and markers for each `Store` group.
   - `hue='Store'`: Color-codes lines by Store name.
   - `style='Store'`: Gives distinct line styles (solid vs dashed) to Store A and B.

8. SHOW THE OUTPUT:
   Line plot saved as '02_line_plot.png'!

9. EXPLAIN THE OUTPUT:
   The plot displays two color-coded lines tracking revenue growth across quarters for Store A and Store B with an automatic legend.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Line plot without markers.
    plt.figure()
    sns.lineplot(data=df, x='Quarter', y='Revenue', hue='Store')
    plt.savefig("line_no_markers.png", bbox_inches='tight')
    plt.close()
    print("Practice line plot saved!")

11. ONE SMALL CHALLENGE:
    Create a line plot using parameter `errorbar=None` to disable automatic error band shading.

12. COMMON MISTAKE:
    Passing a non-categorical column to `hue` (like a unique ID column), resulting in hundreds of unreadable color lines.

13. ONE INTERVIEW QUESTION:
    Question: What does Seaborn `sns.lineplot()` calculate automatically when there are multiple Y observations per X value?
    Answer: By default, `sns.lineplot()` calculates the mean line and draws a 95% confidence interval translucent shadow band around it.

14. SUMMARY:
   `sns.lineplot()` plots line trends and categorizes data groups effortlessly using `hue` and `style`.
"""

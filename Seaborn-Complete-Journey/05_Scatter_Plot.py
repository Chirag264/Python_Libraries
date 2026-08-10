r"""
===============================================================================
SEABORN COMPLETE JOURNEY: 05_Scatter_Plot.py
===============================================================================
Lesson 5: Scatter Plots & Multi-Variable Mapping (sns.scatterplot)
===============================================================================

1. TOPIC NAME:
   Scatter Plots (`sns.scatterplot()`, `hue`, `style`, `size`)

2. SIMPLE EXPLANATION:
   `sns.scatterplot()` plots points on a 2D grid to show the correlation between 
   two numerical features. Seaborn extends scatter plots by letting us map 
   3rd and 4th variables to dot colors (`hue`), dot shapes (`style`), and dot sizes (`size`).

3. WHY DO WE USE IT?
   To visualize multi-dimensional relationships (e.g. Income vs Spending, color-coded by Age Group).

4. REAL-LIFE EXAMPLE:
   Plotting Customer Age (X) vs Annual Spend (Y), using dot colors (`hue`) for Membership Level (Gold, Silver).

5. SYNTAX:
   sns.scatterplot(data=df, x='X_Col', y='Y_Col', hue='Cat_Col', size='Num_Col', style='Cat_Col')

6. ONE EASY PROGRAM:
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

sns.set_theme(style='whitegrid')

# Customer Spend Dataset
data = {
    'Age': [22, 25, 35, 45, 50, 28, 60, 40],
    'Spend': [150, 200, 450, 700, 800, 300, 950, 600],
    'Member': ['No', 'No', 'Yes', 'Yes', 'Yes', 'No', 'Yes', 'Yes'],
    'Visits': [2, 3, 5, 8, 10, 4, 12, 7]
}
df = pd.DataFrame(data)

plt.figure(figsize=(7, 4.5))

# Scatter plot mapping Age (X), Spend (Y), Member (hue), Visits (size)
sns.scatterplot(data=df, x='Age', y='Spend', hue='Member', size='Visits', sizes=(50, 200), palette='Set1')

plt.title("Customer Age vs Spend (Color: Member Status, Size: Visits)")
plt.savefig("05_scatter_plot.png", bbox_inches='tight')
plt.close()

print("Scatter plot saved as '05_scatter_plot.png'!")

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `sns.scatterplot(data=df, x='Age', y='Spend', hue='Member', size='Visits')`: Plots Age on X-axis, Spend on Y-axis, colors dots by Member status (`Yes/No`), and scales dot sizes by store Visits.
   - `sizes=(50, 200)`: Sets minimum and maximum marker sizes.
   - `palette='Set1'`: Sets qualitative color palette.

8. SHOW THE OUTPUT:
   Scatter plot saved as '05_scatter_plot.png'!

9. EXPLAIN THE OUTPUT:
   The plot displays 4 dimensions of data in a single clean visual: older customers spend more, members have higher visit counts (larger dots).

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Scatter plot with style mapping.
    plt.figure()
    sns.scatterplot(data=df, x='Age', y='Spend', style='Member', s=100)
    plt.savefig("scatter_style.png", bbox_inches='tight')
    plt.close()
    print("Practice scatter plot saved!")

11. ONE SMALL CHALLENGE:
    Create a scatter plot of Height vs Weight, color-coded by Gender.

12. COMMON MISTAKE:
    Forgetting to set `sizes=(min, max)` when using `size='Num_Col'`, resulting in markers that are either too tiny or too huge.

13. ONE INTERVIEW QUESTION:
    Question: How many data dimensions can `sns.scatterplot()` represent on a 2D canvas?
    Answer: Up to 5 dimensions: X-axis (1), Y-axis (2), Color hue (3), Marker shape style (4), and Marker size (5).

14. SUMMARY:
   `sns.scatterplot()` visualizes correlations between numerical variables while encoding additional features using color, shape, and size.
"""

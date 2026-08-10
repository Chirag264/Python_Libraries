r"""
===============================================================================
SEABORN COMPLETE JOURNEY: 13_FacetGrid.py
===============================================================================
Lesson 13: Multi-Panel Categorical Grids (sns.FacetGrid, map)
===============================================================================

1. TOPIC NAME:
   Multi-Panel Facet Grids (`sns.FacetGrid()`, `map()`, `col`, `row`, `hue`)

2. SIMPLE EXPLANATION:
   `sns.FacetGrid()` creates a grid of subplots categorized by discrete variables across 
   rows (`row='Col_A'`) and columns (`col='Col_B'`). 
   We then map a plotting function (like `plt.scatter`, `sns.histplot`, or `sns.barplot`) 
   across every grid panel automatically using `.map()`.

3. WHY DO WE USE IT?
   To visualize complex multi-dimensional data split by categorical facets (e.g. Sales Trends split by Region across columns and Year across rows).

4. REAL-LIFE EXAMPLE:
   Splitting a sales chart into 4 separate side-by-side panels: North, South, East, and West regions.

5. SYNTAX:
   g = sns.FacetGrid(data=df, col='Category_Col', row='Category_Row', hue='Group_Col')
   g.map(sns.scatterplot, 'X_Col', 'Y_Col')
   g.add_legend()

6. ONE EASY PROGRAM:
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

sns.set_theme(style='whitegrid')

# Restaurant Dataset
data = {
    'Total_Bill': [15, 20, 25, 30, 18, 22, 28, 35, 12, 16, 24, 32],
    'Tip': [2.5, 3.0, 4.0, 5.0, 2.8, 3.5, 4.2, 5.5, 2.0, 2.5, 3.8, 4.8],
    'Time': ['Lunch', 'Lunch', 'Lunch', 'Lunch', 'Dinner', 'Dinner', 'Dinner', 'Dinner', 'Lunch', 'Lunch', 'Dinner', 'Dinner'],
    'Smoker': ['No', 'No', 'Yes', 'Yes', 'No', 'No', 'Yes', 'Yes', 'No', 'Yes', 'No', 'Yes']
}
df = pd.DataFrame(data)

# Initialize 1x2 FacetGrid split by 'Time' (Lunch vs Dinner)
g = sns.FacetGrid(data=df, col='Time', hue='Smoker', palette='Set1', height=4, aspect=1.1)

# Map scatter plot onto each grid panel
g.map(sns.scatterplot, 'Total_Bill', 'Tip', s=70)
g.add_legend()

g.fig.subplots_adjust(top=0.8)
g.fig.suptitle("Total Bill vs Tip by Meal Time & Smoker Status")

plt.savefig("13_facetgrid.png", bbox_inches='tight')
plt.close()

print("FacetGrid plot saved as '13_facetgrid.png'!")

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `sns.FacetGrid(data=df, col='Time', hue='Smoker')`: Creates a subplot grid with columns split by `Time` (`Lunch` vs `Dinner`) and color-coded by `Smoker` status.
   - `g.map(sns.scatterplot, 'Total_Bill', 'Tip')`: Maps a scatter plot of `Total_Bill` vs `Tip` onto each grid panel.
   - `g.add_legend()`: Adds a unified legend box.

8. SHOW THE OUTPUT:
   FacetGrid plot saved as '13_facetgrid.png'!

9. EXPLAIN THE OUTPUT:
   The plot displays two side-by-side scatter plot panels: Lunch on the left and Dinner on the right, each showing Total Bill vs Tip color-coded by Smoker status.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Map histplot across FacetGrid columns.
    g_hist = sns.FacetGrid(data=df, col='Time', height=3.5)
    g_hist.map(sns.histplot, 'Total_Bill', bins=5, color='teal')
    plt.savefig("facet_hist.png", bbox_inches='tight')
    plt.close()
    print("Practice facet histplot saved!")

11. ONE SMALL CHALLENGE:
    Create a 2x2 FacetGrid splitting by `row='Smoker'` and `col='Time'`.

12. COMMON MISTAKE:
    Forgetting `.add_legend()` on a FacetGrid object, causing `hue` color meanings to remain unlabeled.

13. ONE INTERVIEW QUESTION:
    Question: What is the main difference between `sns.relplot()` / `sns.catplot()` and `sns.FacetGrid()`?
    Answer: `relplot()` and `catplot()` are figure-level convenience wrapper functions built on top of `FacetGrid` that draw facet grids automatically.

14. SUMMARY:
   `sns.FacetGrid()` creates multi-panel subplot grids categorized across rows and columns using `.map()`.
"""

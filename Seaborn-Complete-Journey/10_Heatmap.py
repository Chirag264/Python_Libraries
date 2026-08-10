r"""
===============================================================================
SEABORN COMPLETE JOURNEY: 10_Heatmap.py
===============================================================================
Lesson 10: Correlation Heatmaps & Matrix Grids (sns.heatmap)
===============================================================================

1. TOPIC NAME:
   Correlation Matrix Heatmaps (`sns.heatmap()`, `annot=True`, `cmap`, `fmt`)

2. SIMPLE EXPLANATION:
   A Heatmap displays 2D numerical data or correlation matrices using color-coded cells. 
   Warm colors (red/orange) represent high positive values/correlations, while cool colors 
   (blue/purple) represent low or negative values. 
   `annot=True` writes numerical values directly inside each grid cell.

3. WHY DO WE USE IT?
   To instantly spot linear relationships between pairs of numerical features 
   during Machine Learning feature selection (`df.corr()`).

4. REAL-LIFE EXAMPLE:
   A thermal camera image where hot red spots indicate high body temperature and cool blue spots indicate cold temperature.

5. SYNTAX:
   sns.heatmap(df.corr(), annot=True, cmap='coolwarm', fmt='.2f', linewidths=0.5)

6. ONE EASY PROGRAM:
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

sns.set_theme(style='white')

# Numerical Housing Dataset
data = {
    'House_Size': [1000, 1500, 2000, 2500, 3000],
    'Bedrooms': [2, 3, 3, 4, 5],
    'Age_Years': [20, 15, 10, 5, 2],
    'Price': [200, 300, 420, 550, 700]
}
df = pd.DataFrame(data)

# Compute Pearson correlation matrix
corr_matrix = df.corr()

plt.figure(figsize=(7, 5))

# Draw correlation heatmap with numerical values printed inside cells
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt='.2f', linewidths=0.5, vmin=-1, vmax=1)

plt.title("Housing Feature Correlation Heatmap")

plt.savefig("10_heatmap.png", bbox_inches='tight')
plt.close()

print("Heatmap saved as '10_heatmap.png'!")

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `corr_matrix = df.corr()`: Computes Pearson correlation coefficients (-1 to +1) for all numerical column pairs.
   - `sns.heatmap(corr_matrix, annot=True, cmap='coolwarm')`: Renders color-coded matrix grid, displaying exact correlation numbers inside cells (`annot=True`).
   - `fmt='.2f'`: Formats numbers inside cells to 2 decimal places.
   - `vmin=-1, vmax=1`: Sets color scale boundaries from -1 to +1.

8. SHOW THE OUTPUT:
   Heatmap saved as '10_heatmap.png'!

9. EXPLAIN THE OUTPUT:
   `House_Size` and `Price` exhibit a strong positive correlation (+0.99, deep red), while `Age_Years` and `Price` show a negative correlation (-0.99, deep blue).

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Plot heatmap with 'Blues' colormap and no cell annotations.
    plt.figure()
    sns.heatmap(corr_matrix, cmap='Blues', annot=False)
    plt.savefig("blues_heatmap.png", bbox_inches='tight')
    plt.close()
    print("Practice heatmap saved!")

11. ONE SMALL CHALLENGE:
    Create a correlation heatmap for 5 features in a dataset using `cmap='viridis'`.

12. COMMON MISTAKE:
    Passing a raw non-numerical DataFrame to `sns.heatmap()`. Always compute `.corr()` or pass a purely numeric matrix!

13. ONE INTERVIEW QUESTION:
    Question: Why are correlation heatmaps essential during feature engineering in Machine Learning?
    Answer: They help detect multicollinearity (highly correlated input features) so redundant or collinear variables can be dropped before model training.

14. SUMMARY:
   `sns.heatmap()` visualizes correlation matrices using color gradients (`cmap='coolwarm'`) and cell number labels (`annot=True`).
"""

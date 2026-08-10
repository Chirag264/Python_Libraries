r"""
===============================================================================
SEABORN COMPLETE JOURNEY: 11_Pairplot.py
===============================================================================
Lesson 11: Pairwise Scatter Matrices & Feature Relationships (sns.pairplot)
===============================================================================

1. TOPIC NAME:
   Pairwise Scatter Matrices (`sns.pairplot()`, `hue`, `diag_kind`, `palette`)

2. SIMPLE EXPLANATION:
   `sns.pairplot()` creates a grid of scatter plots comparing every numerical column 
   in a DataFrame against every other numerical column. 
   Along the diagonal line (where a column is paired with itself), Seaborn draws 
   distribution plots (histograms or KDE density curves).

3. WHY DO WE USE IT?
   To visually inspect all feature pairs in a dataset simultaneously in a single command, 
   making it invaluable for exploratory data analysis (EDA).

4. REAL-LIFE EXAMPLE:
   Taking multi-angle photos of an object from every perspective to understand its overall shape.

5. SYNTAX:
   sns.pairplot(data=df, hue='Target_Col', diag_kind='kde', palette='Set1')

6. ONE EASY PROGRAM:
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

sns.set_theme(style='ticks')

# Synthetic Iris/Flower Measurements Dataset
rng = np.random.default_rng(seed=42)
df = pd.DataFrame({
    'Sepal_Length': np.concatenate([rng.normal(5.0, 0.5, 30), rng.normal(6.5, 0.5, 30)]),
    'Petal_Length': np.concatenate([rng.normal(1.5, 0.3, 30), rng.normal(4.5, 0.6, 30)]),
    'Petal_Width': np.concatenate([rng.normal(0.2, 0.1, 30), rng.normal(1.3, 0.2, 30)]),
    'Species': ['Setosa']*30 + ['Versicolor']*30
})

# Generate Pairplot grid color-coded by Species
g = sns.pairplot(data=df, hue='Species', diag_kind='kde', palette='Set1')

plt.savefig("11_pairplot.png", bbox_inches='tight')
plt.close()

print("Pairplot saved as '11_pairplot.png'!")

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `sns.pairplot(data=df, hue='Species', diag_kind='kde')`: Generates a 3x3 pairwise scatter matrix for `Sepal_Length`, `Petal_Length`, and `Petal_Width`, color-coding points by `Species` and drawing KDE density curves on the diagonal.
   - `diag_kind='kde'`: Sets diagonal charts to smooth Kernel Density Estimates (KDE).

8. SHOW THE OUTPUT:
   Pairplot saved as '11_pairplot.png'!

9. EXPLAIN THE OUTPUT:
   The pairplot matrix instantly reveals that `Petal_Length` vs `Petal_Width` perfectly separates `Setosa` flowers from `Versicolor` flowers.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Pairplot with histogram diagonal using diag_kind='hist'.
    g_hist = sns.pairplot(data=df, hue='Species', diag_kind='hist')
    plt.savefig("pairplot_hist.png", bbox_inches='tight')
    plt.close()
    print("Practice pairplot saved!")

11. ONE SMALL CHALLENGE:
    Create a pairplot selecting only 2 specific columns using `vars=['Petal_Length', 'Petal_Width']`.

12. COMMON MISTAKE:
    Running `sns.pairplot()` on large DataFrames with 20+ numerical columns, which attempts to draw a 20x20 grid (400 plots!) and crashes system memory. Use parameter `vars=['col1', 'col2']` to select a subset!

13. ONE INTERVIEW QUESTION:
    Question: What object does `sns.pairplot()` return in Seaborn?
    Answer: It returns a `PairGrid` figure object managing a grid of subplots.

14. SUMMARY:
   `sns.pairplot()` generates a grid of pairwise scatter plots and diagonal distributions across numerical DataFrame features.
"""

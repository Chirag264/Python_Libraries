r"""
===============================================================================
SEABORN COMPLETE JOURNEY: 09_Distribution_Plot.py
===============================================================================
Lesson 9: Smooth Probability Density Curves (sns.kdeplot)
===============================================================================

1. TOPIC NAME:
   Kernel Density Estimation Plots (`sns.kdeplot()`, `fill=True`, `hue`, `bw_adjust`)

2. SIMPLE EXPLANATION:
   `sns.kdeplot()` visualizes the continuous probability density function of a variable. 
   It replaces jagged histogram bars with a smooth wave-like curve. 
   Setting `fill=True` shades the area under the curve to highlight probability density volume.

3. WHY DO WE USE IT?
   KDE plots smooth out random sampling noise, making it easy to compare distribution shapes 
   across categories (e.g., Comparing Salary distributions for Men vs Women).

4. REAL-LIFE EXAMPLE:
   Plotting a smooth wave curve representing student IQ test score distributions.

5. SYNTAX:
   sns.kdeplot(data=df, x='Numeric_Col', hue='Cat_Col', fill=True, alpha=0.5)

6. ONE EASY PROGRAM:
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

sns.set_theme(style='whitegrid')

# Synthetic Salary Dataset by Gender
rng = np.random.default_rng(seed=42)
df = pd.DataFrame({
    'Salary': np.concatenate([rng.normal(60000, 10000, 150), rng.normal(75000, 12000, 150)]),
    'Group': ['Group A']*150 + ['Group B']*150
})

plt.figure(figsize=(7, 4.5))

# KDE density plot split by Group with filled area under curve
sns.kdeplot(data=df, x='Salary', hue='Group', fill=True, alpha=0.4, palette='Set1')

plt.title("Salary Probability Density Comparison (KDE Plot)")
plt.xlabel("Salary ($)")
plt.ylabel("Density")

plt.savefig("09_kdeplot.png", bbox_inches='tight')
plt.close()

print("KDE plot saved as '09_kdeplot.png'!")

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `sns.kdeplot(data=df, x='Salary', hue='Group', fill=True)`: Computes and plots continuous probability density curves for Group A and Group B.
   - `fill=True`: Fills area under curves with translucent color shading (`alpha=0.4`).

8. SHOW THE OUTPUT:
   KDE plot saved as '09_kdeplot.png'!

9. EXPLAIN THE OUTPUT:
   The plot displays two smooth overlapping bell curves showing that Group B's salary distribution peaks significantly higher (~$75k) than Group A (~$60k).

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Adjust bandwidth smoothness using bw_adjust=0.5.
    plt.figure()
    sns.kdeplot(data=df, x='Salary', bw_adjust=0.5, color='purple')
    plt.savefig("kde_bandwidth.png", bbox_inches='tight')
    plt.close()
    print("Practice bandwidth KDE plot saved!")

11. ONE SMALL CHALLENGE:
    Create a 2D bivariate KDE contour density plot using `sns.kdeplot(data=df, x='X', y='Y')`.

12. COMMON MISTAKE:
    Confusing `sns.kdeplot()` with `sns.histplot()`. `kdeplot()` outputs probability density rates on the Y-axis (where area under curve = 1.0), whereas `histplot()` outputs raw count numbers.

13. ONE INTERVIEW QUESTION:
    Question: What does `bw_adjust` control in `sns.kdeplot()`?
    Answer: `bw_adjust` (Bandwidth Adjustment) controls curve smoothness. Values < 1.0 make the curve more detailed/jagged, while values > 1.0 make the curve smoother.

14. SUMMARY:
   `sns.kdeplot()` visualizes smooth probability density curves with shaded area fills (`fill=True`).
"""

r"""
===============================================================================
SEABORN COMPLETE JOURNEY: 12_Jointplot.py
===============================================================================
Lesson 12: Bivariate & Marginal Distribution Plots (sns.jointplot)
===============================================================================

1. TOPIC NAME:
   Joint Plots & Marginal Distributions (`sns.jointplot()`, `kind='scatter'|'reg'|'kde'|'hex'`)

2. SIMPLE EXPLANATION:
   `sns.jointplot()` combines a central 2D bivariate plot (like a scatter plot or regression line) 
   with two 1D marginal distribution plots (histograms or KDE curves) placed on the top and right margins. 
   It shows the joint relationship and individual variable distributions together in one figure.

3. WHY DO WE USE IT?
   To examine bivariate feature correlation and marginal distribution distributions simultaneously.

4. REAL-LIFE EXAMPLE:
   Analyzing the relationship between Height and Weight in a central scatter plot while seeing individual Height and Weight histograms along the edges.

5. SYNTAX:
   sns.jointplot(data=df, x='X_Col', y='Y_Col', kind='reg', hue='Cat_Col')

6. ONE EASY PROGRAM:
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

sns.set_theme(style='whitegrid')

# Synthetic Restaurant Dataset: Total Bill vs Tip
rng = np.random.default_rng(seed=42)
total_bill = rng.uniform(10, 50, 100)
tip = total_bill * 0.15 + rng.normal(0, 1, 100)
df = pd.DataFrame({'Total_Bill': total_bill, 'Tip': tip})

# Create Jointplot with regression line and marginal histograms
g = sns.jointplot(data=df, x='Total_Bill', y='Tip', kind='reg', color='darkblue')

g.fig.suptitle("Joint Plot: Total Bill vs Tip (with Linear Regression)", y=1.02)

plt.savefig("12_jointplot.png", bbox_inches='tight')
plt.close()

print("Jointplot saved as '12_jointplot.png'!")

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `sns.jointplot(data=df, x='Total_Bill', y='Tip', kind='reg')`: Plots Total Bill vs Tip with a central scatter plot & fitted linear regression trendline (`kind='reg'`), plus marginal histograms on top and right borders.
   - `g.fig.suptitle(...)`: Adds overarching figure title.

8. SHOW THE OUTPUT:
   Jointplot saved as '12_jointplot.png'!

9. EXPLAIN THE OUTPUT:
   The central plot shows a positive linear correlation between bill size and tip amount, while top/right marginal plots show individual frequency distributions.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Jointplot using hexbin density format (kind='hex').
    plt.figure()
    g_hex = sns.jointplot(data=df, x='Total_Bill', y='Tip', kind='hex', color='teal')
    plt.savefig("jointplot_hex.png", bbox_inches='tight')
    plt.close()
    print("Practice hex jointplot saved!")

11. ONE SMALL CHALLENGE:
    Create a jointplot using 2D KDE contours (`kind='kde'`).

12. COMMON MISTAKE:
    Using `plt.title()` directly instead of `g.fig.suptitle()` on Jointplot `JointGrid` objects, causing titles to overlap top marginal axes.

13. ONE INTERVIEW QUESTION:
    Question: What are the main chart `kind` options available in `sns.jointplot()`?
    Answer: `'scatter'` (default scatter), `'reg'` (scatter + regression trendline), `'kde'` (2D density contours), and `'hex'` (hexagonal binning).

14. SUMMARY:
   `sns.jointplot()` pairs central 2D bivariate plots with top and right marginal 1D distribution charts.
"""

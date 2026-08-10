r"""
===============================================================================
SEABORN COMPLETE JOURNEY: 14_Real_Dataset.py
===============================================================================
Lesson 14: Comprehensive Exploratory Data Analysis (EDA) Dashboard
===============================================================================

1. TOPIC NAME:
   Exploratory Data Analysis Dashboard (Restaurant Tips & Customer Analytics)

2. SIMPLE EXPLANATION:
   In this lesson, we combine multiple Seaborn visualization techniques into a 2x2 
   EDA dashboard grid: Bar plot (mean bill per day), Box plot (tip distribution by smoker status), 
   KDE density plot (party size density), and Heatmap (correlation matrix).

3. WHY DO WE USE IT?
   Building a unified Seaborn EDA dashboard allows data analysts to discover patterns 
   and present holistic findings to stakeholders.

4. REAL-LIFE EXAMPLE:
   An analytics presentation evaluating customer spending behavior, tipping habits, and party sizes at a restaurant chain.

5. SYNTAX:
   Combined Seaborn pipeline using `plt.subplots()`, `sns.barplot()`, `sns.boxplot()`, `sns.kdeplot()`, and `sns.heatmap()`.

6. ONE EASY PROGRAM:
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

sns.set_theme(style='whitegrid')

# Synthetic Restaurant Tips Dataset
rng = np.random.default_rng(seed=42)
n = 120
data = {
    'Total_Bill': rng.uniform(10, 60, n),
    'Tip': rng.uniform(2, 10, n),
    'Party_Size': rng.choice([2, 3, 4, 6], n),
    'Day': rng.choice(['Thur', 'Fri', 'Sat', 'Sun'], n),
    'Smoker': rng.choice(['Yes', 'No'], n)
}
df = pd.DataFrame(data)
df['Tip_Pct'] = (df['Tip'] / df['Total_Bill']) * 100

# Create 2x2 Subplot Grid
fig, axes = plt.subplots(2, 2, figsize=(11, 8))

# Panel 1: Average Total Bill by Day (Bar Plot)
sns.barplot(data=df, x='Day', y='Total_Bill', hue='Day', palette='Blues', legend=False, ax=axes[0, 0])
axes[0, 0].set_title("1. Mean Total Bill by Day ($)")

# Panel 2: Tip Percentage by Smoker Status (Box Plot)
sns.boxplot(data=df, x='Smoker', y='Tip_Pct', hue='Smoker', palette='Set2', legend=False, ax=axes[0, 1])
axes[0, 1].set_title("2. Tip Percentage Distribution by Smoker Status")

# Panel 3: Party Size Density (KDE Plot)
sns.kdeplot(data=df, x='Party_Size', hue='Smoker', fill=True, palette='Set1', ax=axes[1, 0])
axes[1, 0].set_title("3. Party Size Density Distribution")

# Panel 4: Feature Correlation Matrix (Heatmap)
corr = df[['Total_Bill', 'Tip', 'Party_Size', 'Tip_Pct']].corr()
sns.heatmap(corr, annot=True, cmap='coolwarm', fmt='.2f', ax=axes[1, 1])
axes[1, 1].set_title("4. Feature Correlation Matrix")

plt.suptitle("Restaurant Customer Analytics & Tipping Dashboard", fontsize=14, fontweight='bold', y=1.02)
plt.tight_layout()

plt.savefig("14_tips_eda_dashboard.png", bbox_inches='tight')
plt.close()

print("Restaurant Tips EDA Dashboard saved as '14_tips_eda_dashboard.png'!")

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `df['Tip_Pct'] = (df['Tip'] / df['Total_Bill']) * 100`: Calculates tip percentage feature.
   - `sns.barplot(...)` & `sns.boxplot(...)`: Plots aggregated bar charts and box plots onto subplots grid panels `axes[0, 0]` and `axes[0, 1]`.
   - `sns.kdeplot(...)` & `sns.heatmap(...)`: Draws party size KDE distribution and correlation heatmap onto bottom grid panels `axes[1, 0]` and `axes[1, 1]`.

8. SHOW THE OUTPUT:
   Restaurant Tips EDA Dashboard saved as '14_tips_eda_dashboard.png'!

9. EXPLAIN THE OUTPUT:
   The exported image cleanly combines 4 distinct statistical visualizations into a unified executive restaurant analytics dashboard.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Print average tip percentage per day.
    print("Average Tip % by Day:\n", df.groupby('Day')['Tip_Pct'].mean())

11. ONE SMALL CHALLENGE:
    Export the dashboard image with 300 DPI resolution using `plt.savefig("eda_300dpi.png", dpi=300)`.

12. COMMON MISTAKE:
    Forgetting to pass `ax=axes[row, col]` when rendering Seaborn plots inside Matplotlib subplot grids.

13. ONE INTERVIEW QUESTION:
    Question: Why is Seaborn preferred over Matplotlib for creating exploratory data analysis dashboards?
    Answer: Seaborn automatically handles statistical aggregations (means, confidence intervals, KDEs, correlation matrices) with single-line syntax and native Pandas DataFrame integration.

14. SUMMARY:
   Combining Seaborn bar plots, box plots, KDE distributions, and correlation heatmaps creates comprehensive EDA dashboards.
"""

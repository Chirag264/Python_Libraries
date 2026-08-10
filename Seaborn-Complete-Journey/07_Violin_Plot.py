r"""
===============================================================================
SEABORN COMPLETE JOURNEY: 07_Violin_Plot.py
===============================================================================
Lesson 7: Density & Distribution Curves with Violin Plots (sns.violinplot)
===============================================================================

1. TOPIC NAME:
   Violin Plots (`sns.violinplot()`, `split=True`, `inner='quart'`, `palette`)

2. SIMPLE EXPLANATION:
   A Violin Plot combines a Box Plot with a Kernel Density Estimate (KDE) plot. 
   The width of the violin body shows how many data points exist at different values 
   (wider = more values), while the inner lines show boxplot summary metrics. 
   `split=True` allows comparing two categories on opposite halves of a single violin!

3. WHY DO WE USE IT?
   A boxplot shows summary metrics but masks bimodal (double-peaked) distributions. 
   A violin plot reveals the full probability density shape of the data.

4. REAL-LIFE EXAMPLE:
   Visualizing test score shapes for Male vs Female students side-by-side using split violins.

5. SYNTAX:
   sns.violinplot(data=df, x='Cat_Col', y='Num_Col', hue='Binary_Col', split=True, inner='quart')

6. ONE EASY PROGRAM:
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

sns.set_theme(style='whitegrid')

# Synthetic Exam Scores Dataset
rng = np.random.default_rng(seed=42)
data = {
    'Subject': ['Math']*50 + ['Science']*50,
    'Score': np.concatenate([rng.normal(70, 10, 50), rng.normal(80, 5, 50)]),
    'Gender': ['Male', 'Female']*50
}
df = pd.DataFrame(data)

plt.figure(figsize=(7, 4.5))

# Split Violin plot comparing Male vs Female scores per Subject
sns.violinplot(data=df, x='Subject', y='Score', hue='Gender', split=True, inner='quart', palette='muted')

plt.title("Exam Score Density Distribution (Split Violin Plot)")
plt.ylabel("Score (%)")

plt.savefig("07_violin_plot.png", bbox_inches='tight')
plt.close()

print("Violin plot saved as '07_violin_plot.png'!")

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `sns.violinplot(data=df, x='Subject', y='Score', hue='Gender', split=True)`: Draws violin density curves for Math and Science, splitting Male and Female distributions into left and right halves of each violin.
   - `inner='quart'`: Draws interior dashed lines indicating Q1, Median, and Q3 quartiles.
   - `split=True`: Merges binary `hue` categories into a single split violin body.

8. SHOW THE OUTPUT:
   Violin plot saved as '07_violin_plot.png'!

9. EXPLAIN THE OUTPUT:
   Science scores display a narrower, higher-density violin body centered around 80%, while Math scores display a wider spread around 70%.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Violin plot with inner boxplot using inner='box'.
    plt.figure()
    sns.violinplot(data=df, x='Subject', y='Score', inner='box', palette='Set2')
    plt.savefig("violin_box.png", bbox_inches='tight')
    plt.close()
    print("Practice violin plot saved!")

11. ONE SMALL CHALLENGE:
    Create a violin plot showing Total Bill distributions across Days of the week in a restaurant dataset.

12. COMMON MISTAKE:
    Using `split=True` when `hue` has 3 or more categories. `split=True` ONLY works when `hue` has exactly 2 binary categories!

13. ONE INTERVIEW QUESTION:
    Question: What advantage does a Violin Plot have over a standard Box Plot?
    Answer: A Box Plot only shows summary statistics (Q1, Median, Q3), whereas a Violin Plot overlays a smooth Kernel Density Estimate (KDE) curve showing multimodal distribution shapes and clusters.

14. SUMMARY:
   `sns.violinplot()` combines boxplot quartiles with full density distribution shapes (`split=True`).
"""

r"""
===============================================================================
SEABORN COMPLETE JOURNEY: 08_Histogram.py
===============================================================================
Lesson 8: Enhanced Histograms with KDE Overlay (sns.histplot)
===============================================================================

1. TOPIC NAME:
   Enhanced Histograms (`sns.histplot()`, `kde=True`, `bins`, `element`)

2. SIMPLE EXPLANATION:
   `sns.histplot()` plots data frequency distributions into binned bars. 
   Setting `kde=True` overlays a smooth Kernel Density Estimate curve directly over 
   the histogram bars, allowing us to see both exact bin counts and continuous probability density simultaneously.

3. WHY DO WE USE IT?
   To evaluate feature distributions in machine learning (checking for normality, skewness, or zero inflation).

4. REAL-LIFE EXAMPLE:
   Analyzing house price distributions in a city to see if prices cluster around $300k.

5. SYNTAX:
   sns.histplot(data=df, x='Numeric_Col', kde=True, bins=15, color='teal')

6. ONE EASY PROGRAM:
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

sns.set_theme(style='whitegrid')

# Synthetic Customer Age Dataset
rng = np.random.default_rng(seed=42)
ages = rng.normal(loc=35, scale=10, size=300)
df = pd.DataFrame({'Customer_Age': ages})

plt.figure(figsize=(7, 4.5))

# Histplot with overlaid KDE density curve
sns.histplot(data=df, x='Customer_Age', kde=True, bins=15, color='teal')

plt.title("Customer Age Distribution (Histogram + KDE Curve)")
plt.xlabel("Age (Years)")
plt.ylabel("Customer Count")

plt.savefig("08_histplot.png", bbox_inches='tight')
plt.close()

print("Histplot saved as '08_histplot.png'!")

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `sns.histplot(data=df, x='Customer_Age', kde=True, bins=15, color='teal')`: Creates a histogram with 15 bins and overlays a smooth KDE curve.
   - `kde=True`: Enables Kernel Density Estimation curve overlay.

8. SHOW THE OUTPUT:
   Histplot saved as '08_histplot.png'!

9. EXPLAIN THE OUTPUT:
   The plot displays binned bar counts overlaid with a smooth teal KDE curve peaking around age 35.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Histplot split by category using hue.
    df['Gender'] = rng.choice(['Male', 'Female'], size=300)
    plt.figure()
    sns.histplot(data=df, x='Customer_Age', hue='Gender', kde=True, palette='Set1')
    plt.savefig("hist_hue.png", bbox_inches='tight')
    plt.close()
    print("Practice histplot with hue saved!")

11. ONE SMALL CHALLENGE:
    Create a histplot with step element styling using `element='step'`.

12. COMMON MISTAKE:
    Setting `bins` too low or too high. Use `bins='auto'` or choose an appropriate integer based on sample size.

13. ONE INTERVIEW QUESTION:
    Question: What does setting `kde=True` in `sns.histplot()` do?
    Answer: It computes and overlays a non-parametric Kernel Density Estimate probability density curve over the discrete histogram bars.

14. SUMMARY:
   `sns.histplot()` combines discrete frequency bins with continuous KDE probability curves.
"""

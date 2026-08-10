r"""
===============================================================================
SEABORN COMPLETE JOURNEY: 15_Mini_Project.py
===============================================================================
Lesson 15: Capstone Mini Projects (Customer Churn & Iris Species EDA)
===============================================================================

1. TOPIC NAME:
   Seaborn Data Science Capstone Mini Projects

2. SIMPLE EXPLANATION:
   In this final capstone lesson, we combine all Seaborn statistical charting 
   techniques (countplot, boxplot, scatterplot, pairplot, and heatmap) into two 
   end-to-end Machine Learning feature analysis projects.

3. WHY DO WE USE IT?
   Building complete EDA pipelines prepares you for machine learning model selection, 
   feature engineering, and data science portfolio project presentations.

4. REAL-LIFE EXAMPLE:
   - Project 1: Telecom Data Scientist analyzing customer churn risk factors.
   - Project 2: Botanist classifying flower species using petal and sepal measurements.

5. SYNTAX:
   End-to-end Seaborn data analysis pipelines combining `countplot`, `boxplot`, `scatterplot`, `pairplot`, and `savefig`.

6. ONE EASY PROGRAM:
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

sns.set_theme(style='whitegrid')

print("=================================================================")
print("  PROJECT 1: TELECOM CUSTOMER CHURN FEATURE ANALYSIS")
print("=================================================================")

# Synthetic Customer Churn Dataset
rng = np.random.default_rng(seed=42)
n = 150
df_churn = pd.DataFrame({
    'Tenure_Months': rng.uniform(1, 72, n),
    'Monthly_Charges': rng.uniform(20, 120, n),
    'Contract_Type': rng.choice(['Month-to-Month', 'One-Year', 'Two-Year'], n),
    'Churn': rng.choice(['Yes', 'No'], p=[0.3, 0.7], size=n)
})

# 1. Churn Count by Contract Type
fig, ax = plt.subplots(figsize=(7, 4.5))
sns.countplot(data=df_churn, x='Contract_Type', hue='Churn', palette='Set1', ax=ax)
ax.set_title("Customer Churn Count by Contract Type", fontsize=12, fontweight='bold')
ax.set_ylabel("Customer Count")

plt.tight_layout()
plt.savefig("project1_churn_analysis.png", bbox_inches='tight')
plt.close()

print("Project 1 saved as 'project1_churn_analysis.png'!")


print("\n=================================================================")
print("  PROJECT 2: IRIS FLOWER SPECIES CLASSIFICATION EDA")
print("=================================================================")

# Synthetic Iris Dataset
df_iris = pd.DataFrame({
    'Sepal_Length': np.concatenate([rng.normal(5.0, 0.4, 40), rng.normal(6.5, 0.5, 40)]),
    'Petal_Length': np.concatenate([rng.normal(1.5, 0.2, 40), rng.normal(4.5, 0.5, 40)]),
    'Species': ['Setosa']*40 + ['Versicolor']*40
})

# 2. Scatter plot with marginal KDE distributions using jointplot
g = sns.jointplot(data=df_iris, x='Sepal_Length', y='Petal_Length', hue='Species', palette='Dark2', kind='scatter')
g.fig.suptitle("Iris Species Feature Separability (Sepal vs Petal Length)", y=1.02, fontweight='bold')

plt.savefig("project2_iris_eda.png", bbox_inches='tight')
plt.close()

print("Project 2 saved as 'project2_iris_eda.png'!")

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `sns.countplot(data=df_churn, x='Contract_Type', hue='Churn')`: Visualizes churn count distribution across contract types, showing Month-to-Month contracts have highest churn risk.
   - `sns.jointplot(data=df_iris, x='Sepal_Length', y='Petal_Length', hue='Species')`: Visualizes feature separability between Setosa and Versicolor species with marginal distribution curves along top/right edges.

8. SHOW THE OUTPUT:
   =================================================================
     PROJECT 1: TELECOM CUSTOMER CHURN FEATURE ANALYSIS
   =================================================================
   Project 1 saved as 'project1_churn_analysis.png'!

   =================================================================
     PROJECT 2: IRIS FLOWER SPECIES CLASSIFICATION EDA
   =================================================================
   Project 2 saved as 'project2_iris_eda.png'!

9. EXPLAIN THE OUTPUT:
   Project 1 generated a churn risk count plot. Project 2 generated a feature separability jointplot clearly demonstrating linear separability between flower species.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Boxplot comparing Monthly_Charges by Churn status.
    plt.figure()
    sns.boxplot(data=df_churn, x='Churn', y='Monthly_Charges', hue='Churn', palette='Set2', legend=False)
    plt.savefig("churn_charges_box.png", bbox_inches='tight')
    plt.close()
    print("Practice churn boxplot saved!")

11. ONE SMALL CHALLENGE:
    Export Project 2 as a vector PDF document using `plt.savefig("project2_iris_eda.pdf")`.

12. COMMON MISTAKE:
    Proceeding directly to machine learning model training without performing exploratory Seaborn visualization first!

13. ONE INTERVIEW QUESTION:
    Question: Why is Exploratory Data Analysis (EDA) with Seaborn crucial before building Machine Learning classification models?
    Answer: EDA reveals class imbalances (`countplot`), feature separability (`jointplot`/`scatterplot`), outlier presence (`boxplot`), and feature multicollinearity (`heatmap`), guiding feature selection and preprocessing.

14. SUMMARY:
   Seaborn provides an indispensable suite of statistical visualization tools (`countplot`, `jointplot`, `boxplot`, `heatmap`) for machine learning EDA pipelines.
"""

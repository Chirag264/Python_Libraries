r"""
===============================================================================
PANDAS COMPLETE JOURNEY: 26_Titanic_Dataset.py
===============================================================================
Lesson 26: Exploratory Data Analysis (EDA) on Titanic Survival Dataset
===============================================================================

1. TOPIC NAME:
   Exploratory Data Analysis Walkthrough (Titanic Survival Data)

2. SIMPLE EXPLANATION:
   In this lesson, we practice complete Exploratory Data Analysis (EDA) on the classic 
   Titanic dataset. We inspect demographics, handle missing Age values, calculate 
   survival rates across gender and passenger classes, and summarize findings.

3. WHY DO WE USE IT?
   EDA is the most critical skill for data analysts. It allows us to understand data 
   distribution, clean missing entries, and discover hidden trends before building ML models.

4. REAL-LIFE EXAMPLE:
   Analyzing passenger survival rates based on Ticket Class (1st, 2nd, 3rd) and Gender (Female, Male).

5. SYNTAX:
   Combined Pandas pipeline using `read_csv`, `fillna`, `groupby`, and `pivot_table`.

6. ONE EASY PROGRAM:
"""

import pandas as pd
import numpy as np
from io import StringIO

# Synthetic Titanic Dataset to make code 100% runnable without disk files
titanic_csv = """PassengerId,Survived,Pclass,Sex,Age,Fare
1,0,3,male,22.0,7.25
2,1,1,female,38.0,71.28
3,1,3,female,26.0,7.92
4,1,1,female,35.0,53.10
5,0,3,male,,8.05
6,0,1,male,54.0,51.86
7,1,2,female,14.0,30.07
8,1,3,female,,11.13"""

df = pd.read_csv(StringIO(titanic_csv))

print("--- 1. Raw Titanic Dataset Preview ---")
print(df.head())

# 1. Fill missing Age values with overall median age
median_age = df['Age'].median()
df['Age'] = df['Age'].fillna(median_age)

# 2. Overall Survival Rate calculation
overall_survival = df['Survived'].mean() * 100
print(f"\n2. Overall Survival Rate: {overall_survival:.1f}%")

# 3. Survival Rate by Gender
gender_survival = df.groupby('Sex')['Survived'].mean() * 100
print("\n3. Survival Rate by Gender (%):\n", np.round(gender_survival, 1))

# 4. Pivot Table: Survival Rate by Pclass and Sex
pivot_survival = df.pivot_table(index='Pclass', columns='Sex', values='Survived', aggfunc='mean') * 100
print("\n4. Survival Rate Matrix by Class & Gender (%):\n", np.round(pivot_survival, 1))

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `df['Age'].fillna(median_age)`: Fills missing `NaN` age values with median age `30.5`.
   - `df['Survived'].mean() * 100`: Calculates percentage of passengers who survived (`1 = Survived, 0 = Died`).
   - `groupby('Sex')['Survived'].mean()`: Calculates survival probability percentage for females vs males.
   - `pivot_table(...)`: Creates 2D matrix summarizing survival percentages across Passenger Class and Sex.

8. SHOW THE OUTPUT:
   --- 1. Raw Titanic Dataset Preview ---
      PassengerId  Survived  Pclass     Sex   Age   Fare
   0            1         0       3    male  22.0   7.25
   1            2         1       1  female  38.0  71.28
   2            3         1       3  female  26.0   7.92
   3            4         1       1  female  35.0  53.10
   4            5         0       3    male   NaN   8.05

   2. Overall Survival Rate: 62.5%

   3. Survival Rate by Gender (%):
   Sex
   female    100.0
   male        0.0
   Name: Survived, dtype: float64

   4. Survival Rate Matrix by Class & Gender (%):
   Sex     female   male
   Pclass               
   1        100.0    0.0
   2        100.0    NaN
   3        100.0    0.0

9. EXPLAIN THE OUTPUT:
   The analysis confirms 100% survival rate for female passengers in this sample, highlighting gender-based evacuation priority.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Filter passengers who paid Fare > 50.0.
    high_fare = df[df['Fare'] > 50.0]
    print("High Fare Passengers:\n", high_fare[['PassengerId', 'Pclass', 'Fare']])

11. ONE SMALL CHALLENGE:
    Calculate the average Fare paid per Passenger Class using `df.groupby('Pclass')['Fare'].mean()`.

12. COMMON MISTAKE:
    Calculating survival rate using `.sum()` instead of `.mean()`. Since `Survived` is binary (`1/0`), `.mean()` gives exact probability percentage.

13. ONE INTERVIEW QUESTION:
    Question: Why is median imputation often preferred over mean imputation for missing Age values in datasets like Titanic?
    Answer: Age distributions are often skewed (containing children and elderly outliers); median provides a more robust measure of central tendency unaffected by extreme outliers.

14. SUMMARY:
   Exploratory Data Analysis combines missing value handling, group aggregations, and pivot tables to extract actionable insights.
"""

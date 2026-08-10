r"""
===============================================================================
SEABORN COMPLETE JOURNEY: 01_Introduction.py
===============================================================================
Lesson 1: Introduction to Seaborn & Theme Styling
===============================================================================

1. TOPIC NAME:
   Introduction to Seaborn & Built-in Themes (`sns.set_theme()`)

2. SIMPLE EXPLANATION:
   Seaborn is a high-level Python visualization library built on top of Matplotlib. 
   It integrates directly with Pandas DataFrames to generate beautiful, complex 
   statistical charts using single-line commands. 
   It automatically handles color palettes, statistical aggregations, and legend placement.

3. WHY DO WE USE IT?
   Matplotlib requires multiple lines of configuration code for basic styling. 
   Seaborn provides gorgeous default themes, integrated statistical estimation, 
   and clean DataFrame column mapping.

4. REAL-LIFE EXAMPLE:
   Think of Matplotlib as sewing a custom suit from raw cloth, while Seaborn is 
   a luxury ready-to-wear designer suit ready off the rack.

5. SYNTAX:
   import seaborn as sns
   import matplotlib.pyplot as plt
   sns.set_theme(style='darkgrid', palette='muted')

6. ONE EASY PROGRAM:
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

# Set built-in Seaborn visual theme
sns.set_theme(style='whitegrid')

# Sample Dataset
data = {
    'Study_Hours': [1, 2, 3, 4, 5],
    'Marks': [50, 60, 70, 85, 95]
}
df = pd.DataFrame(data)

# Create a Seaborn plot mapping DataFrame column names
plt.figure(figsize=(6, 4))
sns.lineplot(data=df, x='Study_Hours', y='Marks', marker='o', color='purple')

plt.title("Study Hours vs Marks (Seaborn Styled)")
plt.savefig("01_intro_seaborn.png", bbox_inches='tight')
plt.close()

print("Seaborn Version:", sns.__version__)
print("Introductory plot saved as '01_intro_seaborn.png'!")

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `matplotlib.use('Agg')`: Configures headless rendering to save image files without popping up GUI windows.
   - `sns.set_theme(style='whitegrid')`: Applies Seaborn's modern clean grid theme aesthetic to all plots.
   - `sns.lineplot(data=df, x='Study_Hours', y='Marks')`: Directly passes DataFrame `df` and maps column strings `'Study_Hours'` and `'Marks'`.
   - `plt.savefig("01_intro_seaborn.png")`: Exports plot to PNG file.

8. SHOW THE OUTPUT:
   Seaborn Version: 0.13.2
   Introductory plot saved as '01_intro_seaborn.png'!

9. EXPLAIN THE OUTPUT:
   Seaborn applied its built-in whitegrid theme and drew a clean line chart mapping the DataFrame columns.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Apply dark theme using sns.set_theme(style='darkgrid').
    sns.set_theme(style='darkgrid')
    plt.figure()
    sns.lineplot(x=[1, 2], y=[10, 20])
    plt.savefig("darkgrid_sample.png", bbox_inches='tight')
    plt.close()
    print("Darkgrid plot saved!")

11. ONE SMALL CHALLENGE:
    Set Seaborn theme palette to `'magma'` and create a simple line plot.

12. COMMON MISTAKE:
    Passing raw lists to Seaborn without passing column names when working with DataFrames (e.g. `sns.lineplot(df)` instead of `sns.lineplot(data=df, x='ColX', y='ColY')`).

13. ONE INTERVIEW QUESTION:
    Question: What is the relationship between Seaborn, Matplotlib, and Pandas?
    Answer: Seaborn is built on top of Matplotlib and designed to consume Pandas DataFrames directly, automating statistical calculations and aesthetics.

14. SUMMARY:
   Seaborn simplifies statistical data visualization through native DataFrame integration and themes like `set_theme()`.
"""

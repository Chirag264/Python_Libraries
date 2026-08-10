r"""
===============================================================================
SEABORN COMPLETE JOURNEY: 04_Count_Plot.py
===============================================================================
Lesson 4: Category Frequency Tally with Count Plots (sns.countplot)
===============================================================================

1. TOPIC NAME:
   Frequency Count Plots (`sns.countplot()`, `hue`, `palette`)

2. SIMPLE EXPLANATION:
   `sns.countplot()` counts how many times each categorical value appears in a DataFrame 
   column and plots the total counts as bars. 
   It automatically counts frequencies for you without requiring `.value_counts()`!

3. WHY DO WE USE IT?
   Count plots quickly answer frequency questions: How many male vs female customers? 
   How many orders per payment method? How many students per grade?

4. REAL-LIFE EXAMPLE:
   Tallying votes in an election: counting total votes for Candidate A, B, and C.

5. SYNTAX:
   sns.countplot(data=df, x='Category_Col', hue='Sub_Category', palette='crest')

6. ONE EASY PROGRAM:
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

sns.set_theme(style='whitegrid')

# Customer Orders Dataset
data = {
    'Customer_ID': [101, 102, 103, 104, 105, 106, 107],
    'Payment_Method': ['Credit', 'PayPal', 'Credit', 'Cash', 'Credit', 'PayPal', 'Credit'],
    'Gender': ['Male', 'Female', 'Female', 'Male', 'Male', 'Female', 'Male']
}
df = pd.DataFrame(data)

plt.figure(figsize=(7, 4))

# Count plot of Payment_Method split by Gender
sns.countplot(data=df, x='Payment_Method', hue='Gender', palette='viridis')

plt.title("Customer Count by Payment Method & Gender")
plt.xlabel("Payment Method")
plt.ylabel("Number of Customers")

plt.savefig("04_count_plot.png", bbox_inches='tight')
plt.close()

print("Count plot saved as '04_count_plot.png'!")

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `sns.countplot(data=df, x='Payment_Method', hue='Gender')`: Automatically counts row occurrences for each `Payment_Method` category and draws bars split by `Gender`.
   - `palette='viridis'`: Applies sequential viridis color palette.

8. SHOW THE OUTPUT:
   Count plot saved as '04_count_plot.png'!

9. EXPLAIN THE OUTPUT:
   The plot displays Credit as the most popular payment method (4 total customers), followed by PayPal (2) and Cash (1).

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Horizontal count plot by setting y='Payment_Method'.
    plt.figure()
    sns.countplot(data=df, y='Payment_Method', palette='muted')
    plt.savefig("horizontal_countplot.png", bbox_inches='tight')
    plt.close()
    print("Practice horizontal count plot saved!")

11. ONE SMALL CHALLENGE:
    Create a count plot showing the number of passengers per Ticket Class (1st, 2nd, 3rd) in a dataset.

12. COMMON MISTAKE:
    Passing both `x` and `y` to `sns.countplot()`. `countplot()` takes ONLY `x` (for vertical bars) or ONLY `y` (for horizontal bars), because the other axis is automatically computed as the row count!

13. ONE INTERVIEW QUESTION:
    Question: How is `sns.countplot()` different from `sns.barplot()`?
    Answer: `sns.countplot()` takes only 1 categorical axis and counts row occurrences (frequency tally), whereas `sns.barplot()` takes 2 axes (categorical X and numerical Y) and computes an aggregated statistic (like mean or sum).

14. SUMMARY:
   `sns.countplot()` automatically tallies and visualizes row frequencies across categorical columns.
"""

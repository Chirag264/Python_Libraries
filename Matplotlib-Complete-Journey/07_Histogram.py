r"""
===============================================================================
MATPLOTLIB COMPLETE JOURNEY: 07_Histogram.py
===============================================================================
Lesson 7: Plotting Continuous Distributions with Histograms (plt.hist)
===============================================================================

1. TOPIC NAME:
   Histograms (`plt.hist()`, `bins`, `color`, `edgecolor`)

2. SIMPLE EXPLANATION:
   A Histogram shows the frequency distribution of a continuous numerical variable. 
   It groups numbers into equal-width ranges called **bins** and draws bars showing 
   how many data points fall into each bin. We use `plt.hist(data, bins=10)`.

3. WHY DO WE USE IT?
   Histograms reveal the underlying shape of data distributions (e.g. Bell curve/Normal, 
   skewed left/right, uniform).

4. REAL-LIFE EXAMPLE:
   Counting how many students scored in ranges `50-60`, `60-70`, `70-80`, `80-90`, `90-100`.

5. SYNTAX:
   plt.hist(data, bins=10, color='purple', edgecolor='black')

6. ONE EASY PROGRAM:
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

# Dataset: Student Exam Scores out of 100
rng = np.random.default_rng(seed=42)
exam_scores = rng.normal(loc=75, scale=10, size=200)

plt.figure(figsize=(7, 4))
plt.hist(exam_scores, bins=8, color='mediumpurple', edgecolor='black')

plt.title("Exam Score Frequency Distribution")
plt.xlabel("Score Range")
plt.ylabel("Number of Students")

plt.savefig("07_histogram.png")
plt.close()

print("Histogram saved as '07_histogram.png'!")

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `exam_scores`: 200 synthetic student scores following a normal distribution centered at 75.
   - `plt.hist(exam_scores, bins=8, edgecolor='black')`: Divides score range into 8 equal bin intervals and draws frequency bars with black outlines.
   - `edgecolor='black'`: Draws clean dark lines between adjacent frequency bars.

8. SHOW THE OUTPUT:
   Histogram saved as '07_histogram.png'!

9. EXPLAIN THE OUTPUT:
   The histogram displays a symmetrical bell-shaped curve peaking around the 70-80 score range.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Plot histogram for customer ages with 5 bins.
    ages = [20, 22, 25, 30, 32, 35, 40, 42, 50, 55, 60]
    plt.figure()
    plt.hist(ages, bins=5, color='teal', edgecolor='black')
    plt.savefig("age_hist.png")
    plt.close()
    print("Practice histogram saved!")

11. ONE SMALL CHALLENGE:
    Create a histogram showing daily temperature readings with 10 custom bins.

12. COMMON MISTAKE:
    Confusing Bar Charts (`plt.bar`) and Histograms (`plt.hist`). Bar Charts compare discrete categories with spaces between bars, while Histograms display continuous data distributions with touching bars.

13. ONE INTERVIEW QUESTION:
    Question: How does changing the number of `bins` affect a Histogram?
    Answer: Too few bins oversimplify and hide data patterns, while too many bins introduce noise and jaggedness; choosing an optimal bin count balances resolution and clarity.

14. SUMMARY:
   `plt.hist()` visualizes continuous frequency distributions divided into binned intervals.
"""

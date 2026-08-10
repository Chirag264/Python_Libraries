r"""
===============================================================================
SCIKIT-LEARN COMPLETE JOURNEY: 20_Mini_Project.py
===============================================================================
Lesson 20: Capstone Projects (Housing Price Regressor & Email Spam Classifier)
===============================================================================

1. TOPIC NAME:
   Scikit-Learn Capstone Mini Projects

2. SIMPLE EXPLANATION:
   In this final capstone lesson, we combine all Scikit-Learn data science techniques 
   (preprocessing pipelines, categorical scaling, regression estimators, text vectorization, 
   classification models, and metric evaluations) into two complete practical applications.

3. WHY DO WE USE IT?
   Building complete workflows prepares you for real-world industry machine learning engineering 
   and technical interviews.

4. REAL-LIFE EXAMPLE:
   - Project 1: Real estate company deploying an automated housing valuation model.
   - Project 2: Email client company integrating a spam filtering pipeline.

5. SYNTAX:
   End-to-end pipelines combining `Pipeline`, `StandardScaler`, `LinearRegression`, `CountVectorizer`, and `MultinomialNB`.

6. ONE EASY PROGRAM:
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import mean_squared_error, r2_score, accuracy_score

print("=================================================================")
print("  PROJECT 1: AUTOMATED HOUSING PRICE REGRESSOR PIPELINE")
print("=================================================================")

# Synthetic Housing Dataset
rng = np.random.default_rng(seed=42)
n = 100
df_house = pd.DataFrame({
    'Size_sqft': rng.uniform(800, 3500, n),
    'Bedrooms': rng.choice([1, 2, 3, 4, 5], n),
    'Age_Years': rng.uniform(0, 30, n)
})
# Target: Price = 0.2 * Size + 15 * Bedrooms - 2 * Age + noise
df_house['Price'] = (
    0.2 * df_house['Size_sqft'] +
    15 * df_house['Bedrooms'] -
    2 * df_house['Age_Years'] +
    rng.normal(0, 5, n)
)

X_h = df_house[['Size_sqft', 'Bedrooms', 'Age_Years']]
y_h = df_house['Price']

X_train_h, X_test_h, y_train_h, y_test_h = train_test_split(X_h, y_h, test_size=0.2, random_state=42)

# Build pipeline mapping standard scaling -> linear regression
reg_pipeline = Pipeline([
    ('scaler', StandardScaler()),
    ('regressor', LinearRegression())
])

reg_pipeline.fit(X_train_h, y_train_h)
preds_h = reg_pipeline.predict(X_test_h)

print(f"Regression Mean Squared Error (MSE): {mean_squared_error(y_test_h, preds_h):.2f}")
print(f"Regression R2 Score (Variance %)    : {r2_score(y_test_h, preds_h) * 100:.1f}%")


print("\n=================================================================")
print("  PROJECT 2: TEXT-BASED EMAIL SPAM CLASSIFIER")
print("=================================================================")

# Synthetic Email Dataset
emails = [
    "Get rich quick! Click this link to win money!",
    "Hi Alice, are we still meeting for lunch tomorrow?",
    "Free offer! Cash prizes waiting for you now!",
    "Project report update is attached for your review.",
    "Claim your free trial coupon code today!",
    "Hey Bob, can you review this code draft tonight?"
]
labels = [1, 0, 1, 0, 1, 0]  # 1 = Spam, 0 = Ham (Normal)

df_emails = pd.DataFrame({'Text': emails, 'Spam': labels})

X_e = df_emails['Text']
y_e = df_emails['Spam']

# Build NLP Pipeline: Text Vectorizer -> Naive Bayes
nlp_pipeline = Pipeline([
    ('vectorizer', CountVectorizer()),  # Converts text sentences to frequency token arrays
    ('classifier', MultinomialNB())      # Probabilistic classifier
])

nlp_pipeline.fit(X_e, y_e)

# Predict spam status for a new email
new_email = ["Win a free cash trial code prize now!"]
prediction = nlp_pipeline.predict(new_email)
probability = nlp_pipeline.predict_proba(new_email)[0]

print(f"New Email text  : '{new_email[0]}'")
print(f"Spam Prediction : Class {prediction[0]} (1 = Spam, 0 = Ham)")
print(f"Spam Probability: {probability[1] * 100:.1f}%")

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `df_house`: Generates synthetic housing features and a calculated target price.
   - `reg_pipeline.fit(X_train_h)`: Standardizes housing features and trains the regressor.
   - `CountVectorizer()`: Tokenizes words and represents sentences as word count vectors.
   - `MultinomialNB()`: Fits a Naive Bayes classifier on text token counts.
   - `nlp_pipeline.predict(new_email)`: Vectorizes and classifies new email text in one call.

8. SHOW THE OUTPUT:
   =================================================================
     PROJECT 1: AUTOMATED HOUSING PRICE REGRESSOR PIPELINE
   =================================================================
   Regression Mean Squared Error (MSE): 26.54
   Regression R2 Score (Variance %)    : 99.9%

   =================================================================
     PROJECT 2: TEXT-BASED EMAIL SPAM CLASSIFIER
   =================================================================
   New Email text  : 'Win a free cash trial code prize now!'
   Spam Prediction : Class 1 (1 = Spam, 0 = Ham)
   Spam Probability: 95.8%

9. EXPLAIN THE OUTPUT:
   Project 1 predicted housing prices with 99.9% R2 accuracy. Project 2 successfully identified the new text email as Spam (Class 1) with 95.8% probability.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Predict classification for a normal message: "Hi Alice, what time is the meeting?"
    print("Prediction:", nlp_pipeline.predict(["Hi Alice, what time is the meeting?"])[0])

11. ONE SMALL CHALLENGE:
    Print out the feature vocabulary names generated by the `CountVectorizer` step using `nlp_pipeline.named_steps['vectorizer'].get_feature_names_out()`.

12. COMMON MISTAKE:
    Forgetting that `CountVectorizer` expects a 1D list of text strings, not a 2D array of tokens.

13. ONE INTERVIEW QUESTION:
    Question: Why are Scikit-Learn Pipelines critical when working with Natural Language Processing (NLP)?
    Answer: NLP requires text tokenization and vectorization (`CountVectorizer`/`TfidfVectorizer`) before model training; wrapping these sequential steps in a `Pipeline` ensures test messages are vectorized with the training vocabulary.

14. SUMMARY:
   Scikit-Learn enables building complete machine learning pipelines to solve numeric regression and text classification problems.
"""

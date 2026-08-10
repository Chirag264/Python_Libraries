r"""
===============================================================================
PANDAS COMPLETE JOURNEY: 16_String_Operations.py
===============================================================================
Lesson 16: Vectorized String Operations (.str accessor)
===============================================================================

1. TOPIC NAME:
   Vectorized String Manipulations (`.str.lower()`, `.str.upper()`, `.str.contains()`, `.str.replace()`)

2. SIMPLE EXPLANATION:
   Text data in Pandas columns often contains inconsistent casing, extra spaces, or special characters. 
   Pandas provides the `.str` accessor to apply Python string functions (like `.lower()`, `.contains()`, `.replace()`) 
   to an entire column of text at once without writing loops.

3. WHY DO WE USE IT?
   Cleaning text data (Natural Language Processing preprocessing, cleaning email addresses, 
   standardizing state names) requires fast vectorized string functions.

4. REAL-LIFE EXAMPLE:
   Converting customer email addresses to lowercase so `'John@Gmail.com'` and `'john@gmail.com'` match.

5. SYNTAX:
   df['Col'].str.lower()
   df['Col'].str.upper()
   df['Col'].str.contains('keyword')
   df['Col'].str.replace('old', 'new')

6. ONE EASY PROGRAM:
"""

import pandas as pd

# Raw text dataset
data = {
    'Customer': [' Alice Smith ', 'BOB JONES', 'charlie brown'],
    'Email': ['ALICE@gmail.com', 'bob@YAHOO.COM', 'charlie@gmail.com']
}
df = pd.DataFrame(data)

print("Original Text DataFrame:\n", df)

# 1. Strip whitespace and convert to Title Case
df['Clean_Customer'] = df['Customer'].str.strip().str.title()

# 2. Convert Email to lowercase
df['Clean_Email'] = df['Email'].str.lower()

# 3. Filter rows where Email contains 'gmail'
gmail_users = df[df['Clean_Email'].str.contains('gmail')]

print("\nCleaned DataFrame:\n", df[['Clean_Customer', 'Clean_Email']])
print("\nGmail Users Only:\n", gmail_users[['Clean_Customer', 'Clean_Email']])

r"""
7. EXPLAIN EVERY LINE OF CODE:
   - `df['Customer'].str.strip()`: Trims leading/trailing whitespace from strings.
   - `.str.title()`: Converts strings to Title Case (`'Alice Smith'`).
   - `df['Email'].str.lower()`: Converts all emails to lowercase.
   - `df['Clean_Email'].str.contains('gmail')`: Evaluates to `True` for emails containing string `'gmail'`.

8. SHOW THE OUTPUT:
   Original Text DataFrame:
            Customer              Email
   0    Alice Smith     ALICE@gmail.com
   1       BOB JONES      bob@YAHOO.COM
   2   charlie brown  charlie@gmail.com

   Cleaned DataFrame:
       Clean_Customer        Clean_Email
   0     Alice Smith    alice@gmail.com
   1       Bob Jones      bob@yahoo.com
   2   Charlie Brown  charlie@gmail.com

   Gmail Users Only:
       Clean_Customer        Clean_Email
   0     Alice Smith    alice@gmail.com
   2   Charlie Brown  charlie@gmail.com

9. EXPLAIN THE OUTPUT:
   Names were cleaned and formatted in Title Case, emails were lowercased, and Gmail users were successfully filtered.

10. ONE SMALL PRACTICE PROGRAM:
    # Practice: Extract the first name by splitting on space.
    first_names = df['Clean_Customer'].str.split(' ').str[0]
    print("First Names:", first_names.tolist())

11. ONE SMALL CHALLENGE:
    Use `.str.replace('@yahoo.com', '@outlook.com')` to replace Yahoo email domains with Outlook.

12. COMMON MISTAKE:
    Forgetting the `.str` accessor (writing `df['Col'].lower()` instead of `df['Col'].str.lower()`), which causes `AttributeError: 'Series' object has no attribute 'lower'`.

13. ONE INTERVIEW QUESTION:
    Question: How do you extract substrings or check for regex patterns in a Pandas string column?
    Answer: By using `.str.extract(pattern)` or `.str.contains(pattern, regex=True)`.

14. SUMMARY:
   The `.str` accessor provides vectorized text processing functions (`lower`, `upper`, `strip`, `contains`, `replace`).
"""

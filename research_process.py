import pandas as pd

# Basic QA script for DeepThought assignment CSV
df = pd.read_csv("companies.csv")
print("Rows:", len(df))
print("Unique companies:", df["Company name"].nunique())
print("Missing websites:", df["Website"].isna().sum())
print("Band counts:")
print(df["Band"].value_counts())

# Expected output: 25 rows, 25 unique companies, 0 missing websites.

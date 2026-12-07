import pandas as pd

df = pd.read_csv("books.csv")

print("First 5 rows:")
print(df.head())
print()
print("Rows and columns:", df.shape)
print()
print("Column info:")
print(df.info())
print()
print("Missing values in each column:")
print(df.isnull().sum())
print()
print("Duplicate rows:", df.duplicated().sum())
print()

df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

df["title"] = df["title"].str.strip()
df["availability"] = df["availability"].str.strip()
df["price"] = df["price"].astype(str).str.replace(r"[^0-9.]", "", regex=True)
df["price"] = pd.to_numeric(df["price"], errors="coerce")

rating_numbers = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}
df["rating"] = df["rating"].map(rating_numbers)

df = df.dropna(subset=["title"])
df["price"] = df["price"].fillna(df["price"].median())
df["rating"] = df["rating"].fillna(df["rating"].mode()[0])
df["availability"] = df["availability"].fillna("Unknown")
df["link"] = df["link"].fillna("Unknown")

df = df.drop_duplicates()

df["price"] = df["price"].astype(float)
df["rating"] = df["rating"].astype(int)

print("Missing values after cleaning:")
print(df.isnull().sum())
print()
print("Data types after cleaning:")
print(df.dtypes)
print()

df.to_csv("books_cleaned.csv", index=False)
print("Saved books_cleaned.csv with", len(df), "rows")

import pandas as pd

# Load dataset
df = pd.read_csv("dataset.csv")

# First 5 rows
print(df.head())

# Dataset information
print(df.info())

# Missing values
print(df.isnull().sum())

# Remove duplicate rows
df = df.drop_duplicates()

# Fill missing Age values with average age
df["Age"] = df["Age"].fillna(df["Age"].mean())

# Save cleaned dataset
df.to_csv("cleaned_dataset.csv", index=False)

print("Data cleaning completed!")
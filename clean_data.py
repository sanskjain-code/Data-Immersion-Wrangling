import pandas as pd

# Load dataset
df = pd.read_csv("sales_dataset.csv")

# First 5 rows
print(df.head())

# Dataset information
print(df.info())

# Missing values
print(df.isnull().sum())

# Remove duplicate rows
df = df.drop_duplicates()

# Fill missing values
df = df.fillna("Not Available")

# Save cleaned dataset
df.to_csv("cleaned_dataset.csv", index=False)

print("Data cleaning completed!")
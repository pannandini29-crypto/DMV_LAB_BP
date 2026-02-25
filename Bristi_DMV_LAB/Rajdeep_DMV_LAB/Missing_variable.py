import pandas as pd
import numpy as np

# Step 1: Create a dataset

data = {
    "Name": ["A", "B", "C", "D", "E"],
    "Age": [20, 21, np.nan, 23, None],
    "Marks": [85, np.nan, 78, 88, None]
}

df = pd.DataFrame(data)

print("Original Dataset:")
print(df)

# Step 2: Identify Missing Values

print("\nChecking for Missing Values (True = Missing):")
print(df.isnull())

print("\nTotal Missing Values in Each Column:")
print(df.isnull().sum())

# Step 3: Handling Missing Values

# Fill numerical columns with mean
df["Age"] = df["Age"].fillna(df["Age"].mean())
df["Marks"] = df["Marks"].fillna(df["Marks"].mean())

print("\nDataset After Filling Missing Values with Mean:")
print(df)

# Step 4: Alternative Method (Optional for Viva)

# Example: Drop rows with missing values
df_drop = pd.DataFrame(data).dropna()

print("\nDataset After Dropping Missing Rows:")
print(df_drop)
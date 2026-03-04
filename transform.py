import pandas as pd
import os

# Ensure data folder exists
os.makedirs("data", exist_ok=True)

# Load raw data
df = pd.read_csv("data/raw_sales.csv")

print("Original Shape:", df.shape)

# Remove duplicates
df.drop_duplicates(inplace=True)

# Handle missing values
df.dropna(inplace=True)

# Convert date column to datetime
df["order_date"] = pd.to_datetime(df["order_date"])

# Create total_sales column
df["total_sales"] = df["quantity"] * df["unit_price"]

print("After Cleaning Shape:", df.shape)

# Save cleaned data
df.to_csv("data/cleaned_sales.csv", index=False)

print("Transformation complete. Cleaned file created.")
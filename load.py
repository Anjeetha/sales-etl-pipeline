import pandas as pd
import sqlite3

# Connect to SQLite database (creates if not exists)
conn = sqlite3.connect("sales.db")

# Load cleaned data
df = pd.read_csv("data/cleaned_sales.csv")

# Load into database table
df.to_sql("sales", conn, if_exists="replace", index=False)

print("Data loaded into SQLite database successfully.")

conn.close()
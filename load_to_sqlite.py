import sqlite3
import pandas as pd

# Load CSV
df = pd.read_csv("maximum_breaks_official.csv")

# Create SQLite DB
conn = sqlite3.connect("snooker_147s.db")

# Write table
df.to_sql(
    "maximum_breaks",
    conn,
    if_exists="replace",
    index=False
)

conn.close()
print("Loaded data into snooker_147s.db (table: maximum_breaks)")

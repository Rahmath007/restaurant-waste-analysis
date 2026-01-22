import sqlite3
import pandas as pd

db_path = "data/Restaurant.db"
csv_path = "data/waste_logs.csv"

waste_df = pd.read_csv(csv_path)


with sqlite3.connect(db_path) as conn:
    waste_df.to_sql("WasteLogs", conn, if_exists="replace", index=False)
    

print(f"Loaded {len(waste_df)} rows into WasteLogs table")
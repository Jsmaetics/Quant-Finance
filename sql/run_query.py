import sqlite3
import pandas as pd

with sqlite3.connect("quant_tesco.db") as conn:
    with open("windows_returns.sql", "r", encoding="utf-8") as f:
        query = f.read()
    df = pd.read_sql_query(query, conn)

print(df.to_string(index=False))
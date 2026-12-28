import sqlite3
import pandas as pd
import yfinance as yf

# 1. Connect to your database file
conn = sqlite3.connect("quant_tesco.db")
4
# 2. Create the table (safe to re-run)
conn.execute("""
    CREATE TABLE IF NOT EXISTS prices (
        trade_date  TEXT PRIMARY KEY,
        close_price REAL NOT NULL,
        volume      INTEGER
    )
""")

# 3. Download 5 years of Tesco data and load it in
hist = yf.download("TSCO.L", period="5y", auto_adjust=True)
close = hist["Close"].squeeze()
volume = hist["Volume"].squeeze()

rows = [
    (idx.strftime("%Y-%m-%d"), float(c), int(v) if pd.notna(v) else None)
    for idx, c, v in zip(close.index, close.values, volume.values)
]

conn.executemany("""
    INSERT INTO prices (trade_date, close_price, volume)
    VALUES (?, ?, ?)
    ON CONFLICT(trade_date) DO UPDATE SET
        close_price = excluded.close_price,
        volume      = excluded.volume
""", rows)

conn.commit()
conn.close()

print(f"Done! Loaded {len(rows)} rows into prices.")
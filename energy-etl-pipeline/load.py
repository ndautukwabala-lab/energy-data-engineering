"""Load the transformed CSV into a local SQLite database."""
from pathlib import Path
import sqlite3

import pandas as pd


def load_data(source=Path("data/sample_clean.csv"), database=Path("energy.db")):
    df = pd.read_csv(source)
    if df.empty or "period" not in df:
        raise ValueError("Expected a non-empty cleaned CSV containing period.")
    with sqlite3.connect(database) as conn:
        df.to_sql("energy_data", conn, if_exists="replace", index=False)
        loaded = conn.execute("SELECT COUNT(*) FROM energy_data").fetchone()[0]
    if loaded != len(df):
        raise RuntimeError("SQLite row count did not match the transformed input.")
    print(f"Loaded {loaded} rows into {database}.")
    return loaded


if __name__ == "__main__":
    load_data()

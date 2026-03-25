import sqlite3
import pandas as pd

def create_database():
    print("Creating database...")

    # Connect / Create DB
    conn = sqlite3.connect("superstore.db")

    # Load CSV
    df = pd.read_csv("train.csv", encoding="latin1")

    # Clean column names (IMPORTANT)
    df.columns = df.columns.str.strip().str.replace(" ", "_")

    # Save to SQLite
    df.to_sql("orders", conn, if_exists="replace", index=False)

    conn.close()

    print("Database created successfully!")

if __name__ == "__main__":
    create_database()
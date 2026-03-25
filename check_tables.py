import sqlite3

conn = sqlite3.connect("superstore.db")
cursor = conn.cursor()

cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = cursor.fetchall()
cursor.execute("SELECT * FROM orders LIMIT 5;")
rows = cursor.fetchall()

for row in rows:
    print(row)
print("Tables:", tables)

conn.close()
import sqlite3

def extract_schema_chunks(db_path="superstore.db"):

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = cursor.fetchall()

    schema_chunks = []

    for table in tables:
        table_name = table[0]

        table_text = f"Table: {table_name}\nColumns:\n"

        cursor.execute(f"PRAGMA table_info({table_name});")
        columns = cursor.fetchall()

        for col in columns:
            column_name = col[1]
            data_type = col[2]
            table_text += f"- {column_name} ({data_type})\n"

        schema_chunks.append(table_text)

    conn.close()

    return schema_chunks


if __name__ == "__main__":
    chunks = extract_schema_chunks()
    for chunk in chunks:
        print(chunk)
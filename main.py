import sqlite3
from sql_generator import SQLGenerator
from insight_generator import InsightGenerator


def execute_query(sql):
    conn = sqlite3.connect("superstore.db")
    cursor = conn.cursor()

    try:
        cursor.execute(sql)
        rows = cursor.fetchall()
        conn.close()
        return rows
    except Exception as e:
        conn.close()
        return f"SQL Error: {e}"


if __name__ == "__main__":

    generator = SQLGenerator()
    insight_model = InsightGenerator()

    print("=== Retail SQL Assistant ===")
    print("Type 'exit' to quit.\n")

    while True:
        user_query = input("Ask your query: ")

        if user_query.lower() == "exit":
            break

        sql = generator.generate_sql(user_query)

        print("\nGenerated SQL:\n", sql)

        result = execute_query(sql)

        print("\nRaw Result:\n", result)

        # Generate AI Insight
        insight = insight_model.generate_insight(user_query, result)

        print("\nBusiness Insight:\n", insight)
        print("\n----------------------------------\n")
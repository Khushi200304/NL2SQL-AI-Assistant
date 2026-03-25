import streamlit as st
import sqlite3
from sql_generator import SQLGenerator
from insight_generator import InsightGenerator


# ----------------------------
# Database Execution Function
# ----------------------------
def execute_query(sql):
    conn = sqlite3.connect("superstore.db")
    cursor = conn.cursor()

    try:
        cursor.execute(sql)
        rows = cursor.fetchall()
        columns = [desc[0] for desc in cursor.description]
        conn.close()
        return rows, columns
    except Exception as e:
        conn.close()
        return f"SQL Error: {e}", None


# ----------------------------
# Initialize Models
# ----------------------------
sql_generator = SQLGenerator()
insight_generator = InsightGenerator()


# ----------------------------
# UI Layout
# ----------------------------
st.set_page_config(page_title="Retail AI Analytics", layout="wide")

st.title("📊 AI-Powered Retail Analytics Agent")
st.write("Ask business questions in natural language.")

user_query = st.text_input("Enter your query:")

if st.button("Generate Insight"):

    if user_query.strip() == "":
        st.warning("Please enter a query.")
    else:

        # Generate SQL
        sql = sql_generator.generate_sql(user_query)

        st.subheader("🔎 Generated SQL")
        st.code(sql, language="sql")

        # Execute SQL
        result, columns = execute_query(sql)

        if isinstance(result, str):
            st.error(result)
        else:
            st.subheader("📋 Query Result")
            st.dataframe(result)

            # Generate Insight
            insight = insight_generator.generate_insight(user_query, result)

            st.subheader("🧠 Business Insight")
            st.success(insight)
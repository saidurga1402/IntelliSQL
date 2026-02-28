import streamlit as st
import google.generativeai as genai
import sqlite3
import os
from dotenv import load_dotenv
import pandas as pd

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="IntelliSQL", layout="wide")

# ---------------- CUSTOM DARK THEME ----------------
st.markdown("""
<style>
body {
    background-color: #0E1117;
}
.main {
    background: linear-gradient(135deg, #0E1117 0%, #111827 100%);
}
h1, h2, h3 {
    color: #4CAF50;
}
.feature-box {
    background-color: #FF2A00;
    padding: 15px;
    border-radius: 10px;
    margin-bottom: 10px;
}
.big-icon {
    font-size: 120px;
    text-align: center;
}
</style>
""", unsafe_allow_html=True)

# ---------------- LOAD ENV ----------------
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-flash-latest")

# ---------------- SIDEBAR ----------------
st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", ["Home", "About", "Intelligent Query Assistance"])

# ================= HOME PAGE =================
if page == "Home":

    st.markdown("<h1 style='text-align:center;'>Welcome to IntelliSQL!</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align:center;'>Revolutionizing Database Querying with Advanced LLM Capabilities</p>", unsafe_allow_html=True)

    col1, col2 = st.columns([2, 1])

    with col1:
        st.markdown("<div class='big-icon'>⚙️</div>", unsafe_allow_html=True)
        st.markdown("<div class='big-icon'>🗄️</div>", unsafe_allow_html=True)

    with col2:
        st.markdown("## Wide Range of Offerings")

        features = [
            "💡 Intelligent Query Assistance",
            "📊 Data Exploration and Insights",
            "⚡ Efficient Data Retrieval",
            "🚀 Performance Optimization",
            "🧠 Syntax Suggestions",
            "📈 Trend Analysis"
        ]

        for feature in features:
            st.markdown(f"<div class='feature-box'>{feature}</div>", unsafe_allow_html=True)

# ================= ABOUT PAGE =================
elif page == "About":

    st.markdown("<h1>About IntelliSQL</h1>", unsafe_allow_html=True)

    st.write("""
    IntelliSQL is an innovative project designed to revolutionize database querying 
    using advanced Large Language Model (LLM) capabilities.

    It allows users to interact with SQL databases using natural language.

    The system intelligently converts human questions into optimized SQL queries 
    and securely retrieves accurate results.

    Key Technologies Used:
    - Google Gemini AI
    - SQLite Database
    - Streamlit Framework
    - Prompt Engineering
    """)

    st.markdown("### 🚀 Project Highlights")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("<div class='feature-box'>Natural Language → SQL Conversion</div>", unsafe_allow_html=True)
        st.markdown("<div class='feature-box'>Secure Query Execution</div>", unsafe_allow_html=True)
        st.markdown("<div class='feature-box'>Multi-table JOIN Support</div>", unsafe_allow_html=True)

    with col2:
        st.markdown("<div class='feature-box'>Optimized SQL Generation</div>", unsafe_allow_html=True)
        st.markdown("<div class='feature-box'>Query Explanation Feature</div>", unsafe_allow_html=True)
        st.markdown("<div class='feature-box'>Modern Interactive UI</div>", unsafe_allow_html=True)

# ================= QUERY PAGE =================
elif page == "Intelligent Query Assistance":

    st.markdown("<h1>🧠 Intelligent Query Assistant</h1>", unsafe_allow_html=True)

    st.sidebar.header("Database Schema")
    st.sidebar.markdown("""
    customers(id, name, city)  
    orders(order_id, customer_id, product, amount)
    """)

    user_query = st.text_area("Enter your question about the database:")

    def generate_sql(query):
        prompt = f"""
        You are an SQL expert.

        Convert natural language into SQLite SQL query.

        Database Schema:
        customers(id, name, city)
        orders(order_id, customer_id, product, amount)

        Rules:
        - Only SELECT queries
        - No INSERT, UPDATE, DELETE, DROP
        - Use JOIN when required
        - Return only SQL query

        Question:
        {query}
        """
        response = model.generate_content(prompt)
        sql = response.text.strip()
        sql = sql.replace("```sql", "").replace("```", "").strip()
        return sql

    def execute_query(sql):
        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()
        try:
            cursor.execute(sql)
            columns = [col[0] for col in cursor.description]
            rows = cursor.fetchall()
            conn.close()
            return pd.DataFrame(rows, columns=columns)
        except Exception as e:
            conn.close()
            return str(e)

    if st.button("🚀 Generate & Execute"):

        if not user_query.strip():
            st.warning("Please enter a query.")
        else:
            sql_query = generate_sql(user_query)

            if not sql_query.lower().startswith("select"):
                st.error("Only SELECT queries allowed!")
            else:
                st.subheader("Generated SQL")
                st.code(sql_query, language="sql")

                result = execute_query(sql_query)

                if isinstance(result, pd.DataFrame):
                    st.subheader("Results")
                    st.dataframe(result)
                else:
                    st.error(result)

   
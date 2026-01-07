from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import os 
import sqlite3
import pandas as pd
import google.generativeai as genai

# ---------- STREAMLIT CONFIG ----------
st.set_page_config(page_title="CSV → SQL Assistant", layout="wide")

# ---------- GEMINI CONFIG ----------
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# ---------- LOAD CSS ----------
def load_css(path):
    with open(path, "r") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css("style.css")

# ---------- GEMINI SQL GENERATOR ----------
def get_gemini_response(question, prompt):
    model = genai.GenerativeModel("gemini-2.5-flash")
    response = model.generate_content([prompt, question])
    sql = response.text.strip()

    for bad in ["```sql", "```sqlite", "```", "`"]:
        sql = sql.replace(bad, "")

    return sql.strip()

# ---------- RUN SQL ----------
def run_sql_query(sql):
    conn = sqlite3.connect("uploaded.db")
    df = pd.read_sql_query(sql, conn)
    conn.close()
    return df


# ===================== UI START =====================

# ----- HEADER -----
st.markdown("""
<div class="header-box">
    <h1 class="header-title">CSV → SQL Assistant</h1>
    <p class="header-subtext">Upload CSV and ask natural-language SQL questions</p>
</div>
""", unsafe_allow_html=True)

# ----- UPLOAD SECTION -----
st.markdown('<div class="card">', unsafe_allow_html=True)
st.markdown('<div class="card-title">📤 Upload CSV File</div>', unsafe_allow_html=True)

uploaded = st.file_uploader("Select a CSV file", type=["csv"])

if uploaded:
    df = pd.read_csv(uploaded)
    st.markdown('<div class="card-subtitle">Preview</div>', unsafe_allow_html=True)
    st.dataframe(df, use_container_width=True)

    conn = sqlite3.connect("uploaded.db")
    df.to_sql("uploaded_table", conn, if_exists="replace", index=False)
    conn.close()

    st.success("CSV uploaded successfully!")

st.markdown('</div>', unsafe_allow_html=True)
st.markdown("<br>", unsafe_allow_html=True)

# ----- QUESTION SECTION -----
st.markdown('<div class="card">', unsafe_allow_html=True)
st.markdown('<div class="card-title">💬 Ask SQL Questions</div>', unsafe_allow_html=True)

question = st.text_input("Ask Question")

if st.button("Generate SQL"):
    if uploaded is None:
        st.warning("⚠ Please upload a CSV first.")
    else:
        columns = ", ".join(df.columns)

        prompt = f"""
        Convert English to SQL.
        Table: uploaded_table
        Columns: {columns}
        Use SQLite syntax.
        Output ONLY SQL (no markdown).
        """

        sql_query = get_gemini_response(question, prompt)

        st.markdown('<div class="card-subtitle">Generated SQL</div>', unsafe_allow_html=True)
        st.code(sql_query, language="sql")

        try:
            result = run_sql_query(sql_query)
            st.markdown('<div class="card-subtitle">Query Result</div>', unsafe_allow_html=True)
            st.dataframe(result, use_container_width=True)
        except Exception as e:
            st.error(f"❌ SQL Error: {e}")

st.markdown('</div>', unsafe_allow_html=True)

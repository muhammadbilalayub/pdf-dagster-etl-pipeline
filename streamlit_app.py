import streamlit as st
import os
import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv
import time

# -----------------------------
# ENV + DB
# -----------------------------
load_dotenv()

DB_URL = os.getenv("DB_URL")

engine = create_engine(DB_URL)

UPLOAD_FOLDER = "data/new_files"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# -----------------------------
# UI
# -----------------------------
st.set_page_config(
    page_title="PDF ETL Pipeline",
    layout="wide"
)

st.title("📄 PDF ETL Automation System")

st.markdown("---")

# -----------------------------
# FILE UPLOAD
# -----------------------------
uploaded_file = st.file_uploader(
    "Upload PDF File",
    type=["pdf"]
)

if uploaded_file is not None:

    file_path = os.path.join(
        UPLOAD_FOLDER,
        uploaded_file.name
    )

    with open(file_path, "wb") as f:
        f.write(uploaded_file.read())

    st.success(f"✅ File uploaded: {uploaded_file.name}")

    st.info("⏳ Waiting for Dagster sensor to process file...")

    time.sleep(10)

# -----------------------------
# SHOW DATABASE DATA
# -----------------------------
st.markdown("## 📊 Processed Property Data")

try:

    query = "SELECT * FROM property_data ORDER BY id DESC"

    df = pd.read_sql(query, engine)

    if not df.empty:
        st.dataframe(df, use_container_width=True)

    else:
        st.warning("No processed data found.")

except Exception as e:
    st.error(f"Database Error: {e}")

# -----------------------------
# SHOW PROCESSED FILES
# -----------------------------
st.markdown("## 📁 Uploaded Files")

files = os.listdir(UPLOAD_FOLDER)

if files:
    for file in files:
        st.write(f"📄 {file}")
else:
    st.info("No uploaded files yet.")
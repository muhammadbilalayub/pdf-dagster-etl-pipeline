from dagster import asset
from app.extract import extract_pdf_text
from app.transform import clean_text, extract_structured_data
from app.load import create_table, insert_data

PDF_PATH = "data/sample.pdf"


# 1️⃣ Extract Asset
@asset
def pdf_raw_text():
    text = extract_pdf_text(PDF_PATH)
    return text


# 2️⃣ Transform Asset
@asset
def structured_data(pdf_raw_text):
    clean = clean_text(pdf_raw_text)
    data = extract_structured_data(clean)
    return data


# 3️⃣ Load Asset
@asset
def load_to_postgres(structured_data):
    create_table()
    insert_data(structured_data)
    return "Data inserted successfully"
from dagster import job, op, Config

from app.extract import extract_pdf_text
from app.transform import clean_text, extract_structured_data
from app.load import create_table, insert_data


# -----------------------------
# Config Schema
# -----------------------------
class ExtractConfig(Config):
    file_path: str


# -----------------------------
# Extract Operation
# -----------------------------
@op
def extract_op(context):
    file_path = context.op_config["file_path"]
    return extract_pdf_text(file_path)


# -----------------------------
# Transform Operation
# -----------------------------
@op
def transform_op(raw_text):
    clean = clean_text(raw_text)
    return extract_structured_data(clean)


# -----------------------------
# Load Operation
# -----------------------------
@op
def load_op(data):
    create_table()
    insert_data(data)
    return "DONE"


# -----------------------------
# Dagster Job
# -----------------------------
@job
def pdf_etl_job():
    load_op(transform_op(extract_op()))
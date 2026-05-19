from app.extract import extract_pdf_text
from app.transform import clean_text, extract_structured_data
from app.load import create_table, insert_data

file_path = "data/sample.pdf"

# Step 1: Extract
raw_text = extract_pdf_text(file_path)

# Step 2: Transform
clean = clean_text(raw_text)
data = extract_structured_data(clean)

print("STRUCTURED DATA:", data)

# Step 3: Load to DB
create_table()
insert_data(data)

print("DATA INSERTED INTO DATABASE ✅")
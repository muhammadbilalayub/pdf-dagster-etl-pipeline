from app.extract import extract_pdf_text
from app.transform import clean_text, extract_structured_data

file_path = "data/sample.pdf"

# Step 1: Extract
raw_text = extract_pdf_text(file_path)

# Step 2: Clean
clean = clean_text(raw_text)

# Step 3: Transform
structured = extract_structured_data(clean)

print("\n===== STRUCTURED DATA =====\n")
print(structured)
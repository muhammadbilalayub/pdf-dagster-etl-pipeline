from app.extract import extract_pdf_text

file_path = "data/sample.pdf"

text = extract_pdf_text(file_path)

print("\n===== EXTRACTED TEXT =====\n")
print(text[:1000])  # first 1000 chars
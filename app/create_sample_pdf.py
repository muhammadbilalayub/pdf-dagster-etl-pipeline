from reportlab.pdfgen import canvas
import os

def create_sample_pdf(output_path="data/sample.pdf"):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    c = canvas.Canvas(output_path)

    c.setFont("Helvetica", 12)

    c.drawString(100, 800, "Real Estate Report")
    c.drawString(100, 770, "Property ID: 1024")
    c.drawString(100, 740, "Location: Islamabad, Pakistan")
    c.drawString(100, 710, "Price: 250000 USD")
    c.drawString(100, 680, "Size: 1200 sqft")
    c.drawString(100, 650, "Status: Available")

    c.save()

    print(f"Sample PDF created at: {output_path}")


if __name__ == "__main__":
    create_sample_pdf()
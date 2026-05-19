import re

def clean_text(text: str) -> str:
    """
    Basic text cleaning
    """
    text = re.sub(r'\s+', ' ', text)
    return text.strip()


def extract_structured_data(text: str) -> dict:
    """
    Convert raw PDF text into structured data
    """

    data = {}

    # Property ID
    property_id = re.search(r'Property ID:\s*(\d+)', text)
    if property_id:
        data["property_id"] = int(property_id.group(1))

    # Location
    location = re.search(r'Location:\s*([\w\s,]+)', text)
    if location:
        data["location"] = location.group(1).strip()

    # Price
    price = re.search(r'Price:\s*(\d+)', text)
    if price:
        data["price"] = int(price.group(1))

    # Size
    size = re.search(r'Size:\s*(\d+)', text)
    if size:
        data["size_sqft"] = int(size.group(1))

    # Status
    status = re.search(r'Status:\s*(\w+)', text)
    if status:
        data["status"] = status.group(1)

    return data
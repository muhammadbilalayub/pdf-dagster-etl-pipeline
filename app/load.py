from app.db import engine
from sqlalchemy import text

def create_table():
    query = """
    CREATE TABLE IF NOT EXISTS property_data (
        id SERIAL PRIMARY KEY,
        property_id INTEGER,
        location TEXT,
        price INTEGER,
        size_sqft INTEGER,
        status TEXT
    );
    """

    with engine.connect() as conn:
        conn.execute(text(query))
        conn.commit()

def insert_data(data: dict):
    query = text("""
        INSERT INTO property_data
        (property_id, location, price, size_sqft, status)
        VALUES (:property_id, :location, :price, :size_sqft, :status)
    """)

    with engine.connect() as conn:
        conn.execute(query, data)
        conn.commit()

def create_tracking_table():
    query = """
    CREATE TABLE IF NOT EXISTS processed_files (
        id SERIAL PRIMARY KEY,
        file_name TEXT UNIQUE
    );
    """

    with engine.connect() as conn:
        conn.execute(text(query))
        conn.commit()


def is_file_processed(file_name: str) -> bool:
    query = text("""
        SELECT 1 FROM processed_files WHERE file_name = :file_name
    """)

    with engine.connect() as conn:
        result = conn.execute(query, {"file_name": file_name}).fetchone()
        return result is not None


def mark_file_processed(file_name: str):
    query = text("""
        INSERT INTO processed_files (file_name)
        VALUES (:file_name)
        ON CONFLICT (file_name) DO NOTHING
    """)

    with engine.connect() as conn:
        conn.execute(query, {"file_name": file_name})
        conn.commit()
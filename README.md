🚀 PDF Dagster ETL Pipeline

A production-style event-driven ETL pipeline built using Python, Dagster, PostgreSQL (Neon), Streamlit, and Docker.

This project automatically processes uploaded PDF documents, extracts structured property data, transforms it, stores it into PostgreSQL, and visualizes results through a Streamlit dashboard.

📌 Features

✅ PDF Upload Interface (Streamlit)
✅ Automatic PDF Detection using Dagster Sensors
✅ ETL Pipeline (Extract → Transform → Load)
✅ PostgreSQL Cloud Database (Neon)
✅ Dynamic File Processing
✅ Duplicate File Prevention
✅ Dockerized Deployment
✅ Event-Driven Architecture
✅ Real-Time Dashboard View

🧱 Tech Stack
🐍 Python 3.11
⚙️ Dagster (Data Orchestration)
🐘 PostgreSQL / Neon DB
📄 pdfplumber (PDF Parsing)
🐼 Pandas
🌐 Streamlit
🐳 Docker & Docker Compose
🧩 SQLAlchemy

📂 Project Structure
pdf_dagster_pipline/
│
├── app/
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   ├── db.py
│   ├── create_sample_pdf.py
│
├── dagster_pipeline/
│   ├── __init__.py
│   ├── assets.py
│   ├── jobs.py
│   ├── sensors.py
│   ├── definitions.py
│
├── data/
│   ├── sample.pdf
│   ├── new_files/
│
├── streamlit_app.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── pyproject.toml
├── .env
├── .dockerignore
└── README.md

⚙️ System Workflow
User Uploads PDF
        ↓
Streamlit UI
        ↓
PDF saved to monitored folder
        ↓
Dagster Sensor detects new file
        ↓
ETL Pipeline starts automatically
        ↓
PDF text extracted
        ↓
Data transformed into structured format
        ↓
Stored in PostgreSQL (Neon)
        ↓
Results displayed on Streamlit dashboard

📄 Sample Extracted Data
{
  "property_id": 1024,
  "location": "Islamabad, Pakistan",
  "price": 250000,
  "size_sqft": 1200,
  "status": "Available"
}

🚀 Local Setup
1️⃣ Clone Repository
git clone https://github.com/muhammadbilalayub/pdf-dagster-etl-pipeline.git
cd pdf-dagster-etl-pipeline

2️⃣ Create Virtual Environment
Windows

3️⃣ Install Dependencies
pip install -r requirements.txt

4️⃣ Configure Environment Variables
Create .env

5️⃣ Run Dagster
dagster dev
Dagster UI:
http://localhost:3000

Streamlit UI:
http://localhost:8501

⚠️ IMPORTANT
After opening Dagster UI:
Go to:
Automation → Sensors
Enable: pdf_file_sensor

🐳 Docker Deployment
Build & Run Complete System
docker compose up --build

🌐 Services
Dagster UI
http://localhost:3000
Streamlit Dashboard
http://localhost:8501

📄 Docker Architecture
streamlit container
        ↓
shared folder
        ↓
dagster container
        ↓
Neon PostgreSQL

🧠 ETL Pipeline Components
📥 Extract Layer
Reads uploaded PDF files
Extracts raw text using pdfplumber
File:
app/extract.py

🧹 Transform Layer
Cleans extracted text
Uses Regex parsing
Converts raw text into structured JSON
File:
app/transform.py

🗄️ Load Layer
Creates PostgreSQL tables
Inserts structured records
Tracks processed files
File:
app/load.py

⚙️ Dagster Components
Assets

Define ETL processing steps.

File:
dagster_pipeline/assets.py
Jobs

Pipeline execution logic.

File:

dagster_pipeline/jobs.py
Sensors

Automatically monitor new PDF uploads.

File:

dagster_pipeline/sensors.py

📊 Dashboard Features

✅ Upload PDF files
✅ View processed records
✅ Real-time database data
✅ Uploaded files list
✅ Automated ETL processing

🔥 Production Features

✅ Event-driven processing
✅ Dynamic file ingestion
✅ Dockerized deployment
✅ Cloud PostgreSQL integration
✅ Duplicate file prevention
✅ Sensor-based orchestration

🧪 Testing the Pipeline

1️⃣ Start Dagster

dagster dev

2️⃣ Start Streamlit

streamlit run streamlit_app.py

3️⃣ Upload PDF through dashboard

4️⃣ Dagster sensor auto-triggers ETL pipeline

5️⃣ Data appears in PostgreSQL + dashboard

⚠️ Common Issues & Fixes
❌ Sensor not triggering
✔ Solution
Ensure sensor is enabled in Dagster UI
Ensure PDF is uploaded to:
data/new_files/
❌ Database connection error
✔ Solution

Check .env

DB_URL=your_connection_string
❌ Docker build issues
✔ Solution

Rebuild containers:

docker compose down

docker compose up --build
❌ Module Import Errors
✔ Solution

Ensure:

dagster_pipeline/__init__.py


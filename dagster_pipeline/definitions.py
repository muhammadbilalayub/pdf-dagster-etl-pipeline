from dagster import Definitions

from dagster_pipeline.assets import (
    pdf_raw_text,
    structured_data,
    load_to_postgres
)

from dagster_pipeline.sensors import pdf_file_sensor
from dagster_pipeline.jobs import pdf_etl_job


defs = Definitions(
    assets=[
        pdf_raw_text,
        structured_data,
        load_to_postgres
    ],
    jobs=[pdf_etl_job],
    sensors=[pdf_file_sensor]
)
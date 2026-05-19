import os
from dagster import sensor, RunRequest
from app.load import is_file_processed, mark_file_processed, create_tracking_table

WATCH_FOLDER = "data/new_files"


@sensor(job_name="pdf_etl_job")
def pdf_file_sensor(context):

    create_tracking_table()

    files = os.listdir(WATCH_FOLDER)

    for file in files:

        if not file.endswith(".pdf"):
            continue

        file_path = os.path.join(WATCH_FOLDER, file)

        if is_file_processed(file):
            continue

        mark_file_processed(file)

        yield RunRequest(
            run_key=file,
            run_config={
                "ops": {
                    "extract_op": {
                        "config": {
                            "file_path": file_path
                        }
                    }
                }
            }
        )
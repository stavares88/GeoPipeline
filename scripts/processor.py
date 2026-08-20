from pathlib import Path
import csv

from config import REQUIRED_COLUMNS


def process_file(file_path):
    path = Path(file_path)

    try:
        print(f"Processing file: {path.name}")

        with open(path, newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            if reader.fieldnames is None:
                return False, "CSV file does not contain a header row."

            missing_columns = [
                column
                for column in REQUIRED_COLUMNS
                if column not in reader.fieldnames
            ]

            if missing_columns:
                return False, (
                    f"CSV is missing required columns: {', '.join(missing_columns)}"
                )

            rows = list(reader)

        data_row_count = len(rows)

        return True, (
            f"Processing completed successfully: {path.name}\n"
            f"Data rows found: {data_row_count}"
        )

    except Exception as error:
        return False, f"Processing failed: {error}"
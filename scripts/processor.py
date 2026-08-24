from pathlib import Path
import csv

from config import REQUIRED_COLUMNS
from database import create_database, insert_locations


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

        for row_number, row in enumerate(rows, start=2):
            try:
                latitude = float(row["latitude"])
                longitude = float(row["longitude"])
            except ValueError:
                return False, (
                    f"Invalid coordinate value in row {row_number}."
                )

            if not -90 <= latitude <= 90:
                return False, (
                    f"Latitude out of range in row {row_number}: {latitude}"
                )

            if not -180 <= longitude <= 180:
                return False, (
                    f"Longitude out of range in row {row_number}: {longitude}"
                )

        create_database()
        insert_locations(rows)

        data_row_count = len(rows)

        return True, (
            f"Processing completed successfully: {path.name}\n"
            f"Data rows found: {data_row_count}"
        )

    except Exception as error:
        return False, f"Processing failed: {error}"
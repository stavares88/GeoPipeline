# GeoPipeline

GeoPipeline is a Python-based geospatial data pipeline that validates location data from CSV files and stores valid records in a SQLite database.

## Features

- Validates CSV input files
- Checks for required columns
- Validates latitude and longitude values
- Ensures latitude values are between -90 and 90
- Ensures longitude values are between -180 and 180
- Stores validated geospatial records in SQLite
- Prevents duplicate location records
- Queries stored location data
- Includes automated unit tests

## Technologies Used

- Python
- SQLite
- SQL
- CSV
- unittest
- Git
- GitHub

## Project Structure

```text
GeoPipeline/
│
├── data/
│   ├── sample_data.csv
│   └── invalid_data.csv
│
├── scripts/
│   ├── config.py
│   ├── database.py
│   ├── main.py
│   ├── processor.py
│   └── query_database.py
│
├── tests/
│   ├── test_database.py
│   └── test_processor.py
│
├── .gitignore
├── README.md
└── requirements.txt
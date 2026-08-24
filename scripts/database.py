import sqlite3
from pathlib import Path


DATABASE_PATH = Path(__file__).parent.parent / "data" / "geopipeline.db"


def create_database():
    connection = sqlite3.connect(DATABASE_PATH)

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS locations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            location_name TEXT NOT NULL,
            latitude REAL NOT NULL,
            longitude REAL NOT NULL,
            UNIQUE(location_name, latitude, longitude)
        )
    """)

    connection.commit()
    connection.close()

    print("Database and locations table are ready.")


def insert_locations(rows):
    connection = sqlite3.connect(DATABASE_PATH)

    cursor = connection.cursor()

    for row in rows:
        cursor.execute("""
            INSERT OR IGNORE INTO LOCATIONS (
                location_name,
                latitude,
                longitude
            )
            VALUES (?, ?, ?)
        """, (
            row["location_name"],
            float(row["latitude"]),
            float(row["longitude"])
        ))

    connection.commit()
    connection.close()


if __name__ == "__main__":
    create_database()
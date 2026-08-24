import sqlite3
from database import DATABASE_PATH


def show_locations():
    connection = sqlite3.connect(DATABASE_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, location_name, latitude, longitude
        FROM locations
    """)

    rows = cursor.fetchall()

    for row in rows:
        print(row)

    connection.close()


if __name__ == "__main__":
    show_locations()
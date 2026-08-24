import sqlite3
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
import sys

sys.path.append(str(Path(__file__).parent.parent / "scripts"))

import database


class TestDatabase(unittest.TestCase):

    def setUp(self):
        self.temp_dir = TemporaryDirectory()
        self.test_database_path = (
            Path(self.temp_dir.name) / "test_geopipeline.db"
        )

        self.original_database_path = database.DATABASE_PATH
        database.DATABASE_PATH = self.test_database_path

    def tearDown(self):
        database.DATABASE_PATH = self.original_database_path
        self.temp_dir.cleanup()

    def test_create_database(self):
        database.create_database()

        self.assertTrue(self.test_database_path.exists())

        connection = sqlite3.connect(self.test_database_path)
        cursor = connection.cursor()

        cursor.execute("""
            SELECT name
            FROM sqlite_master
            WHERE type='table' AND name='locations'
        """)

        result = cursor.fetchone()

        connection.close()

        self.assertIsNotNone(result)

    def test_insert_locations(self):
        database.create_database()

        rows = [
            {
                "location_name": "Fort Collins",
                "latitude": "40.5853",
                "longitude": "-105.0844"
            }
        ]

        database.insert_locations(rows)

        connection = sqlite3.connect(self.test_database_path)
        cursor = connection.cursor()

        cursor.execute("SELECT COUNT(*) FROM locations")

        count = cursor.fetchone()[0]

        connection.close()

        self.assertEqual(count, 1)

    def test_duplicate_locations_are_ignored(self):
        database.create_database()

        rows = [
            {
                "location_name": "Fort Collins",
                "latitude": "40.5853",
                "longitude": "-105.0844"
            }
        ]

        database.insert_locations(rows)
        database.insert_locations(rows)

        connection = sqlite3.connect(self.test_database_path)
        cursor = connection.cursor()

        cursor.execute("SELECT COUNT(*) FROM locations")

        count = cursor.fetchone()[0]

        connection.close()

        self.assertEqual(count, 1)


if __name__ == "__main__":
    unittest.main()
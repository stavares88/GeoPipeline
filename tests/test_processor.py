import sys
import unittest
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "scripts"))

from processor import process_file


class TestProcessor(unittest.TestCase):

    def setUp(self):
        self.project_root = Path(__file__).parent.parent

    def test_valid_csv(self):
        test_file = self.project_root / "data" / "sample_data.csv"

        success, message = process_file(test_file)

        self.assertTrue(success)
        self.assertIn("Data rows found: 1", message)

    def test_missing_required_column(self):
        test_file = self.project_root / "data" / "invalid_data.csv"

        success, message = process_file(test_file)

        self.assertFalse(success)
        self.assertIn("missing required columns", message)


if __name__ == "__main__":
    unittest.main()
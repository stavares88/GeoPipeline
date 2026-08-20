import sys
import unittest
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "scripts"))

from validator import validate_input


class TestValidator(unittest.TestCase):

    def setUp(self):
        self.project_root = Path(__file__).parent.parent

    def test_valid_file(self):
        test_file = self.project_root / "data" / "sample_data.csv"

        is_valid, message = validate_input(test_file)

        self.assertTrue(is_valid)

    def test_missing_file(self):
        test_file = self.project_root / "data" / "missing_data.csv"

        is_valid, message = validate_input(test_file)

        self.assertFalse(is_valid)
        self.assertIn("does not exist", message)

    def test_unsupported_file_type(self):
        test_file = self.project_root / "data" / "sample_data.txt"

        is_valid, message = validate_input(test_file)

        self.assertFalse(is_valid)
        self.assertIn("Unsupported file type", message)


if __name__ == "__main__":
    unittest.main()
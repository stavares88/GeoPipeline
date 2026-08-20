from pathlib import Path
from config import ALLOWED_EXTENSIONS


def validate_input(file_path):
    if not file_path:
        return False, "No input file was provided."

    path = Path(file_path)

    if not path.exists():
        return False, f"File does not exist: {path}"

    if path.suffix.lower() not in ALLOWED_EXTENSIONS:
        return False, f"Unsupported file type: {path.suffix}"

    return True, "Input validation passed."
from pathlib import Path
from validator import validate_input
from processor import process_file


def main():
    project_root = Path(__file__).parent.parent
    test_file = project_root / "data" / "sample_data.csv"

    is_valid, message = validate_input(test_file)

    print(message)

    if is_valid:
        success, processing_message = process_file(test_file)
        print(processing_message)

        if not success:
            print("Pipeline stopped due to processing failure.")
    else:
        print("Pipeline stopped due to input validation failure.")


if __name__ == "__main__":
    main()
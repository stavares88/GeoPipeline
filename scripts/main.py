from pathlib import Path
from validator import validate_input


def main():
    project_root = Path(__file__).parent.parent
    test_file = project_root / "data" / "sample_data.csv"

    is_valid, message = validate_input(test_file)

    print(message)

    if is_valid:
        print(f"Ready to process: {test_file}")
    else:
        print("Pipeline stopped due to input validation failure.")


if __name__ == "__main__":
    main()
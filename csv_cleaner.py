
import csv
import argparse
from pathlib import Path


def clean_csv(input_file, output_file):
    input_path = Path(input_file)
    output_path = Path(output_file)

    if not input_path.is_file():
        raise FileNotFoundError(f"File not found: {input_file}")

    if input_path.resolve() == output_path.resolve():
        raise ValueError("Input and output files must be different.")

    with input_path.open("r", newline="", encoding="utf-8-sig") as source:
        reader = csv.reader(source)
        rows = list(reader)

    if not rows:
        raise ValueError("The CSV file is empty.")

    cleaned_rows = []
    seen = set()

    for row in rows:
        cleaned = tuple(value.strip() for value in row)

        if cleaned in seen:
            continue

        seen.add(cleaned)
        cleaned_rows.append(cleaned)

    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", newline="", encoding="utf-8") as target:
        writer = csv.writer(target)
        writer.writerows(cleaned_rows)

    removed = len(rows) - len(cleaned_rows)

    print(f"Original rows: {len(rows)}")
    print(f"Cleaned rows: {len(cleaned_rows)}")
    print(f"Duplicate rows removed: {removed}")
    print(f"Saved cleaned file to: {output_path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Clean CSV files by trimming spaces and removing duplicates."
    )
    parser.add_argument("input", help="Input CSV file")
    parser.add_argument("output", help="Output CSV file")

    args = parser.parse_args()
    clean_csv(args.input, args.output)

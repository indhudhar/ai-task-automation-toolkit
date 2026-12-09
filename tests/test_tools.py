
import csv
import tempfile
import unittest
from pathlib import Path

from file_organizer import organize_files
from csv_cleaner import clean_csv


class TestFileOrganizer(unittest.TestCase):

    def test_organizes_files_by_extension(self):
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp)
            test_file = folder / "photo.jpg"
            test_file.write_text("sample")

            organize_files(folder)

            self.assertTrue(
                (folder / "Images" / "photo.jpg").exists()
            )

    def test_dry_run_does_not_move_files(self):
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp)
            test_file = folder / "document.pdf"
            test_file.write_text("sample")

            organize_files(folder, dry_run=True)

            self.assertTrue(test_file.exists())


class TestCSVCleaner(unittest.TestCase):

    def test_removes_duplicate_rows_and_spaces(self):
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp)
            source = folder / "input.csv"
            output = folder / "output.csv"

            with source.open("w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow([" Name ", " Age "])
                writer.writerow([" John ", " 25 "])
                writer.writerow([" John ", " 25 "])
                writer.writerow([" Mary ", " 30 "])

            clean_csv(source, output)

            with output.open("r", newline="", encoding="utf-8") as file:
                rows = list(csv.reader(file))

            self.assertEqual(len(rows), 3)
            self.assertEqual(rows[0], ["Name", "Age"])
            self.assertEqual(rows[1], ["John", "25"])
            self.assertEqual(rows[2], ["Mary", "30"])


if __name__ == "__main__":
    unittest.main()

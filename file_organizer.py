
from pathlib import Path
import shutil
import argparse

FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv"],
    "Audio": [".mp3", ".wav", ".aac"],
    "Archives": [".zip", ".rar", ".7z"],
    "Code": [".py", ".js", ".html", ".css", ".java"],
}


def organize_files(folder, dry_run=False):
    folder = Path(folder).expanduser().resolve()

    if not folder.is_dir():
        raise ValueError(f"Folder does not exist: {folder}")

    moved = 0

    for file in folder.iterdir():
        if not file.is_file():
            continue

        category = "Others"

        for name, extensions in FILE_TYPES.items():
            if file.suffix.lower() in extensions:
                category = name
                break

        destination = folder / category / file.name

        if destination.exists():
            print(f"Skipped duplicate: {file.name}")
            continue

        if dry_run:
            print(f"Would move: {file.name} -> {category}/")
        else:
            destination.parent.mkdir(exist_ok=True)
            shutil.move(str(file), str(destination))
            print(f"Moved: {file.name} -> {category}/")

        moved += 1

    print(f"\nFiles processed: {moved}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Organize files into folders by file type."
    )
    parser.add_argument("folder", help="Folder to organize")
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview changes without moving files"
    )

    args = parser.parse_args()
    organize_files(args.folder, args.dry_run)

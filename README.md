# AI Task Automation Toolkit

A collection of simple Python tools to automate everyday tasks and improve productivity.

The goal of this project is to build practical tools that are easy to use, free, and accessible to everyone.

## Features

### 1. File Organizer
Automatically organizes files into folders based on their file extensions.

- Supports images, documents, videos, audio, archives and code files.
- Includes a dry-run option to preview changes.
- Skips duplicate filenames instead of overwriting them.

### 2. CSV Cleaner
Cleans CSV files by removing duplicate rows and unnecessary spaces.

- Removes duplicate rows.
- Trims extra spaces from values.
- Saves the cleaned data into a new CSV file.

## Requirements

- Python 3.8 or later
- No external Python packages required.

## Getting Started

Clone the repository:

```bash
git clone https://github.com/indhudhar/ai-task-automation-toolkit.git
```

Navigate into the project folder:

```bash
cd ai-task-automation-toolkit
```

## Usage

### File Organizer

Preview the changes first:

```bash
python file_organizer.py "/path/to/your/folder" --dry-run
```

Organize files:

```bash
python file_organizer.py "/path/to/your/folder"
```

### CSV Cleaner

```bash
python csv_cleaner.py input.csv output.csv
```

## Project Structure

```text
ai-task-automation-toolkit/
│
├── file_organizer.py
├── csv_cleaner.py
├── README.md
└── LICENSE
```

## Contributing

Contributions, suggestions and bug reports are welcome.

Feel free to open an issue or submit a pull request.

## License

This project is licensed under the MIT License.

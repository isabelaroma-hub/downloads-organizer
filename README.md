# Downloads Organizer

A Python application that automatically organizes files into folders based on their file extensions.

## Features

- Organizes files by category
- Creates folders automatically
- Supports unknown file types (`Others`)
- Handles files without extensions
- Prevents overwriting existing files
- Validates user input
- Includes automated tests with pytest

## Supported Categories

| Category | Examples |
|----------|----------|
| Images | .jpg, .jpeg, .png, .gif |
| Documents | .pdf, .docx, .txt |
| Videos | .mp4, .avi, .mov |
| Archives | .zip, .rar |
| Audio | .mp3, .wav |
| Spreadsheets | .xlsx, .csv |
| Presentations | .pptx |
| Others | Any unsupported extension |

## Technologies

- Python 3
- pathlib
- shutil
- pytest
- Git
- GitHub
- tkinter

## Project Structure

```text
downloads-organizer/
├── src/
├── tests/
├── test_downloads/
├── main.py
├── requirements.txt
└── README.md
```

## How to Run

Clone the repository:

```bash
git clone <repository-url>
```

Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

Run the application:

```bash
python main.py
```

## Run Tests

```bash
python -m pytest
```

## Future Improvements

- Graphical interface
- Configuration file for custom categories
- Logging
- Recursive folder organization
- Duplicate file renaming

## How to Run

1. Clone the repository

```bash
git clone https://github.com/isabelaroma-hub/downloads-organizer.git
```

2. Enter the project directory

```bash
cd downloads-organizer
```

3. Create a virtual environment

```bash
python3 -m venv .venv
```

4. Activate the virtual environment

```bash
source .venv/bin/activate
```

5. Run the application

```bash
python3 main.py
``` 
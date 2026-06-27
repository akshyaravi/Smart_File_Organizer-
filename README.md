# Smart File Organizer 🗂️

A robust, production-ready Python script that automatically organizes files into category folders based on their extensions. Built with clean architecture, this tool is perfect for keeping your Downloads, Desktop, or workspace clutter-free.

## Features ✨

- **Smart Categorization**: Automatically sorts files into `Images`, `PDFs`, `Videos`, `Documents`, and `Others` based on customizable rules.
- **Configurable**: Fully controlled via a `config.json` file. Add or modify file extensions without touching the python code!
- **Safe Operations**: 
  - **Duplicate Handling**: Never overwrites existing files. Automatically appends a counter (e.g., `photo_1.jpg`) if a duplicate is detected.
  - **Dry-Run Mode**: Test your configuration safely! Use the `--dry-run` flag to simulate the process and see what *would* happen without moving any files.
- **Detailed Logging**: Maintains a persistent `organizer.log` file tracking every action, complete with file sizes and creation dates.
- **Progress UI**: Features a sleek terminal progress bar powered by `tqdm`.
- **Thoroughly Tested**: Includes a robust suite of automated unit tests to ensure reliability.

## Installation 🚀

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/smart-file-organizer.git
   cd smart-file-organizer
   ```

2. **Install requirements:**
   This project uses `tqdm` for the progress bar. Install it via pip:
   ```bash
   pip install tqdm
   ```

## Usage 💻

Run the script from your terminal and provide the path to the folder you want to organize:

```bash
# Basic usage
python organizer.py /path/to/your/messy/folder

# Dry-run mode (Simulate the organization safely)
python organizer.py /path/to/your/messy/folder --dry-run
```

### Configuration
You can customize the categories by editing the `config.json` file:
```json
{
  "categories": {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "PDFs": [".pdf"],
    "Documents": [".txt", ".docx", ".xlsx"],
    "Videos": [".mp4", ".mov"]
  },
  "category_names": ["Images", "PDFs", "Documents", "Videos", "Others"]
}
```

## Running Tests 🧪

To run the automated test suite and verify functionality:
```bash
python -m unittest discover
```

## Project Architecture 🏗️
- `organizer.py`: The main entry point featuring the `FileOrganizer` class. Handles CLI arguments, logging, and the core processing loop.
- `utils.py`: Contains modular helper functions for file metadata extraction, configuration loading, and safe path generation.
- `config.json`: The customizable rules engine mapping extensions to destination folders.
- `tests/`: Contains automated unit tests verifying core logic and duplicate handling.

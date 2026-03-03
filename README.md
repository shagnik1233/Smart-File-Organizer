# Smart File Organizer

A simple Python script to automatically organize files in a specified directory into categorized folders based on their extensions.

## Features
- **Automatic Categorization**: Organizes files into `Images`, `Videos`, `Documents`, `Music`, and `Others` folders.
- **Safe Moving**: Prevents overwriting files with the same name by appending a counter to the filename.
- **Dry Run Mode**: Preview the organization process without actually moving any files by setting `dry_run = True` in the script.

## Usage
1. Run the script:
   ```bash
   python organizer.py
   ```
2. Enter the absolute path of the folder you want to organize when prompted.

## Configuration
You can customize the file types and extensions by modifying the `file_types` dictionary in `organizer.py`:
```python
file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Music": [".mp3", ".wav"],
}
```

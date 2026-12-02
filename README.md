# Duplicate File Finder

## Project Description

Duplicate File Finder is a Python GUI application
that helps users find duplicate files in a folder.

## Features

- User-friendly GUI using Tkinter.
- Select a folder.
- Scan files.
- Find duplicate files.
- Display duplicate file details.

 ##Technologies Used

- Python
- Tkinter
- Hashlib
- OS

## Installation

Install the required packages
pip install -r requirements.txt

## How to Run

python main.py

## Project Type

Python Automation Project

## research

**Problem:** We download/copy the same files many times without knowing. This wastes storage, makes backup slow, and creates confusion like `notes.txt` vs `notes_final.txt`. Checking thousands of files manually is impossible.

**Existing Tools:** Windows Search finds only by name. CCleaner is paid and deletes automatically. dupeGuru is heavy. fdupes has no GUI. No simple, free, safe tool for students.

**Our Method:** 1) Select folder. 2) Group by Size first - unique size file can never be duplicate, so we skip it and save time. 3) For same-size files, calculate SHA-256 hash in 8KB chunks - hash is like fingerprint of file. 4) Same Size + Same Hash = Duplicate Group. 5) Show report and export CSV. No auto-delete.

**Result:** Same content, different names = Grouped. Same size, different content = NOT Grouped. Large files handled in chunks. No file deleted.

**Conclusion:** Size + SHA-256 is fast, accurate and safe for duplicate detection.

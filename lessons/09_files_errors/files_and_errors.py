"""Write and read a small text file safely.

The file is created in the current working directory when this script runs.
"""

from pathlib import Path

file_path = Path("practice_note.txt")

try:
    file_path.write_text("I am learning Python step by step.\n", encoding="utf-8")
    content = file_path.read_text(encoding="utf-8")
    print("File content:")
    print(content)
except OSError as error:
    print(f"Could not work with the file: {error}")

# Lesson 09 — Files and Exceptions

Use files to keep information after a program exits. Prefer context managers so files are closed automatically.

```python
from pathlib import Path

path = Path("notes.txt")
path.write_text("Learning Python\n", encoding="utf-8")
print(path.read_text(encoding="utf-8"))
```

Use `try/except` for errors you expect and catch specific exception types.

```python
try:
    number = int(input("Number: "))
except ValueError:
    print("Enter a whole number.")
else:
    print("You entered", number)
finally:
    print("Finished.")
```

File modes: `r` read, `w` write/replace, `a` append, `x` create only if absent. Use UTF-8 for text.

## Practice
1. Save a daily learning log.
2. Read a file and count lines and words.
3. Handle a missing file gracefully.
4. Save tasks one per line.
5. Copy text from one file to another.

- [ ] I can read and write text files.
- [ ] I can use try/except.
- [ ] I understand common file errors.

# Lesson 11 — Modules, Packages, and Imports

A module is a Python file. A package groups related modules. Python's standard library includes useful modules such as `math`, `random`, `statistics`, `datetime`, `pathlib`, `json`, and `csv`.

```python
import math
from pathlib import Path
from datetime import date

print(math.sqrt(81))
print(Path.cwd())
print(date.today())
```

Use a main guard when a file can be run directly or imported:

```python
def main():
    print("Program starts here")

if __name__ == "__main__":
    main()
```

Avoid naming your files after standard-library modules, e.g. `random.py`.

## Practice
1. Use math to calculate a circle's area.
2. Generate a random number for a guessing game.
3. Calculate mean and median with statistics.
4. Move a function into a module and import it.
5. Add a main guard to a practice program.

- [ ] I can import standard-library modules.
- [ ] I can create and import my own module.
- [ ] I understand the main guard.

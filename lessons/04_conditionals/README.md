# Lesson 04 — Conditional Statements

## Learn
Use `if`, `elif`, and `else` to choose which code runs. Python uses indentation to define blocks; use four spaces consistently.

```python
if condition:
    print("First branch")
elif another_condition:
    print("Another branch")
else:
    print("Fallback branch")
```

## Example
```python
try:
    mark = float(input("Mark (0-100): "))
    if not 0 <= mark <= 100:
        print("Mark must be between 0 and 100.")
    elif mark >= 90:
        print("Grade A")
    elif mark >= 75:
        print("Grade B")
    elif mark >= 60:
        print("Grade C")
    elif mark >= 40:
        print("Grade D")
    else:
        print("Grade F")
except ValueError:
    print("Enter a valid number.")
```

## Practice
1. Categorise a number as negative, zero, or positive.
2. Make an age-based ticket calculator.
3. Build a menu with three choices.
4. Validate marks before assigning grades.
5. Make a simple username demo using fictional sample values only.

- [ ] I can write if/elif/else blocks.
- [ ] I can validate input.
- [ ] I can order conditions correctly.

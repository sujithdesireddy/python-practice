# Lesson 02 — Variables and Data Types

## Learn
- Variables are names that refer to values: `score = 95`.
- Common types: `str` (text), `int` (whole number), `float` (decimal), `bool` (True/False).
- Use `type(value)` to inspect a value.
- `input()` returns text. Convert it with `int()` or `float()` when needed.
- Python is dynamically typed: a name can later refer to a value of another type.

## Example
```python
name = input("Name: ").strip()
age_text = input("Age: ").strip()
try:
    age = int(age_text)
    print(f"Hello {name or 'there'}! Next year you will be {age + 1}.")
except ValueError:
    print("Please enter age as a whole number.")
```

## Practice
1. Store your name, course, semester, and favourite subject in variables; print a profile.
2. Ask for two numbers and display their sum. Handle invalid input.
3. Convert Celsius to Fahrenheit using `(celsius * 9 / 5) + 32`.
4. Print the type of five different values.

## Check yourself
- What type does `input()` return?
- Difference between `int` and `float`?
- What does type conversion do?

- [ ] I can create and update variables.
- [ ] I can identify common types.
- [ ] I can convert input safely.

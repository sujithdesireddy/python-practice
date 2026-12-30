# Lesson 07 — Functions

Functions package reusable logic into named blocks.

```python
def greet(name):
    """Return a friendly greeting."""
    return f"Hello, {name}!"

message = greet("Sujit")
print(message)
```

- Parameters are names in a definition; arguments are values passed in a call.
- `return` sends a value back; `print` only displays it.
- Variables created inside a function are normally local to that call.
- Keep functions focused and give them descriptive names.

## Practice
1. Write functions for calculator operations.
2. Write `is_even(number)` returning True or False.
3. Write `calculate_average(numbers)`; handle an empty list.
4. Write a Celsius-to-Fahrenheit converter.
5. Refactor the calculator mini-project to use functions.

- [ ] I can define and call functions.
- [ ] I can return values.
- [ ] I understand parameters and basic scope.

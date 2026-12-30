# Lesson 14 — Debugging and Testing

## Debugging routine
1. Read the complete error message and traceback.
2. Reproduce the issue with a small input.
3. Inspect types, values, paths, and control flow.
4. Use print debugging or the editor debugger.
5. Fix the cause and retest normal, boundary, and invalid cases.

## Assertions and unittest
```python
def add(a, b):
    return a + b

assert add(2, 3) == 5
```

For larger projects, use the built-in `unittest` framework. Test normal cases, boundary cases, invalid inputs, and previously fixed bugs (regression tests).

## Practice
1. Introduce a typo and inspect the traceback.
2. Test an even-number function.
3. Test a calculator with zero and negative numbers.
4. Test functions with empty strings and lists.
5. Add unit tests to a mini-project.

- [ ] I can read a traceback.
- [ ] I can test functions with assertions.
- [ ] I can write a basic unit test.

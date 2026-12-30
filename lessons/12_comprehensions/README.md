# Lesson 12 — Comprehensions and Iteration

Comprehensions create collections from iterables in a compact, readable way.

```python
squares = [number ** 2 for number in range(1, 6)]
even_squares = [number ** 2 for number in range(1, 11) if number % 2 == 0]
names = ["asha", "ravi"]
lengths = {name: len(name) for name in names}
total = sum(number * number for number in range(1000))
```

List comprehensions use square brackets, dictionary comprehensions use braces with key/value pairs, and generator expressions use parentheses. Generators produce values lazily.

Prefer a normal loop when a comprehension becomes long or difficult to read.

## Practice
1. Create squares from 1 to 20.
2. Extract words longer than five characters.
3. Map numbers 1–10 to their cubes.
4. Remove duplicate words while preserving order.
5. Sum squares with a generator expression.

- [ ] I can write list comprehensions.
- [ ] I can read dictionary and set comprehensions.
- [ ] I know when a loop is clearer.

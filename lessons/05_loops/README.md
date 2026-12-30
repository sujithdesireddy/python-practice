# Lesson 05 — Loops

## Learn
Use `for` to iterate over a sequence or `range()`. The stop value in `range(start, stop)` is excluded.

```python
for number in range(1, 6):
    print(number)

attempts = 0
while attempts < 3:
    print("Attempt", attempts + 1)
    attempts += 1
```

Use `while` when repetition depends on a condition. Ensure that condition can eventually become false. `break` exits a loop; `continue` skips to the next iteration.

## Practice
1. Print 1–100 and label each even or odd.
2. Calculate the sum from 1 to n.
3. Print a multiplication table.
4. Create a number guessing game with limited attempts.
5. Print a right-angled star pattern.

- [ ] I can use for and while.
- [ ] I understand range().
- [ ] I can avoid accidental infinite loops.

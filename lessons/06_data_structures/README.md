# Lesson 06 — Python Data Structures

## Learn
| Structure | Ordered? | Changeable? | Duplicates? | Use |
|---|---|---|---|---|
| list | Yes | Yes | Yes | Collection you update |
| tuple | Yes | No | Yes | Fixed group |
| set | No positional order | Yes | No | Unique values |
| dict | Insertion ordered | Yes | Keys unique | Key-value records |

```python
subjects = ["Python", "Maths"]
subjects.append("AI")
coordinates = (10, 20)
unique_numbers = {1, 2, 2, 3}
student = {"name": "Asha", "mark": 92}
student["mark"] = 95
print(student.get("name"))
```

Useful list methods: `append`, `extend`, `insert`, `remove`, `pop`, `sort`. Dictionary methods: `get`, `keys`, `values`, `items`.

## Practice
1. Add, remove, display, and sort items in a shopping list.
2. Remove duplicate numbers using a set.
3. Create a student dictionary and safely read optional keys.
4. Count word frequency using a dictionary.
5. Store three students' marks and calculate the average.

- [ ] I can choose a suitable collection.
- [ ] I can loop through lists and dictionaries.
- [ ] I can add, update, and remove values.

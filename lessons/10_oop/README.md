# Lesson 10 — Object-Oriented Programming

A **class** defines a kind of object. An **object** is an instance of a class.

```python
class Student:
    def __init__(self, name, mark):
        self.name = name
        self.mark = mark

    def has_passed(self):
        return self.mark >= 40

student = Student("Asha", 82)
print(student.name)
print(student.has_passed())
```

- `__init__` initialises a new object.
- `self` refers to the current instance.
- Attributes store data; methods define behaviour.
- Later explore inheritance, composition, properties, and dataclasses.

## Practice
1. Create a Book class with title, author, and availability.
2. Create a Rectangle class with area and perimeter.
3. Create a Student class with a pass/fail method.
4. Create a fictional BankAccount demo with deposit and withdraw.
5. Build a small library using a list of Book objects.

- [ ] I can define a class.
- [ ] I can create objects.
- [ ] I can write instance methods.

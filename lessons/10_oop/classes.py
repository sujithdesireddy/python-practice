"""A small example of a class and objects."""

class Student:
    """Represent a student with a name and course."""

    def __init__(self, name: str, course: str) -> None:
        self.name = name
        self.course = course

    def introduce(self) -> str:
        return f"My name is {self.name} and I am learning {self.course}."


student_one = Student("Alex", "Python")
print(student_one.introduce())

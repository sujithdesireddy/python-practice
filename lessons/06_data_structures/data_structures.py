"""A quick introduction to Python's main collection types."""

# List: ordered and changeable.
subjects = ["Python", "Maths", "English"]
subjects.append("AI")
print("List:", subjects)
print("First subject:", subjects[0])

# Tuple: ordered and not changeable.
coordinates = (10, 20)
print("\nTuple:", coordinates)

# Set: stores unique values.
unique_numbers = {1, 2, 2, 3, 3, 3}
print("\nSet:", unique_numbers)

# Dictionary: stores key-value pairs.
student = {"name": "Alex", "year": 2}
print("\nDictionary:", student)
print("Student name:", student["name"])

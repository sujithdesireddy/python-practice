"""Variables and basic data types."""

name = "Sujit"          # str: text
age = 18                # int: whole number
height_m = 1.69         # float: decimal number
is_learning = True      # bool: True or False

print("Name:", name)
print("Age:", age)
print("Height in metres:", height_m)
print("Learning Python:", is_learning)

print("\nTypes:")
print(type(name))
print(type(age))
print(type(height_m))
print(type(is_learning))

# Convert text input into a number before doing arithmetic.
age_next_year = age + 1
print("\nNext year you will be:", age_next_year)

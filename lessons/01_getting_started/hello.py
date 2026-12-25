"""Your first Python program.

Run: python lessons/01_getting_started/hello.py
"""

print("Hello, world!")
print("Welcome to Python practice.")

# input() reads text typed by the user.
name = input("What is your name? ").strip()

if name:
    print(f"Nice to meet you, {name}!")
else:
    print("Nice to meet you, Python learner!")

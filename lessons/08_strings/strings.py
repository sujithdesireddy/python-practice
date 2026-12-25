"""Useful string operations."""

message = "  Python is fun to learn!  "

print("Original:", repr(message))
print("Trimmed:", message.strip())
print("Uppercase:", message.upper())
print("Lowercase:", message.lower())
print("Replace:", message.replace("fun", "powerful"))

language = "Python"
print("\nFirst character:", language[0])
print("First three characters:", language[:3])
print("Number of characters:", len(language))
print(f"I am learning {language}.")

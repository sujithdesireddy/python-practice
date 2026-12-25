"""Use if, elif, and else to make decisions."""

score = int(input("Enter your score (0-100): "))

if not 0 <= score <= 100:
    print("Please enter a score between 0 and 100.")
elif score >= 90:
    print("Grade: A")
elif score >= 75:
    print("Grade: B")
elif score >= 60:
    print("Grade: C")
elif score >= 40:
    print("Grade: D")
else:
    print("Grade: F")

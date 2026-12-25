"""Create reusable blocks of code with functions."""

def greet(name: str) -> str:
    """Return a greeting for the supplied name."""
    clean_name = name.strip()
    if not clean_name:
        clean_name = "friend"
    return f"Hello, {clean_name}!"


def add(first: float, second: float) -> float:
    """Return the sum of two numbers."""
    return first + second


print(greet("Python learner"))
print("5 + 7 =", add(5, 7))

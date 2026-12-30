"""Small functions to practise testing."""


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b


def is_positive(number):
    return number > 0

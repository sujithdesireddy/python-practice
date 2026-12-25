"""A small command-line calculator using basic Python."""

def calculate(first: float, operator: str, second: float) -> float:
    if operator == "+":
        return first + second
    if operator == "-":
        return first - second
    if operator == "*":
        return first * second
    if operator == "/":
        if second == 0:
            raise ZeroDivisionError("You cannot divide by zero.")
        return first / second
    raise ValueError("Choose one of: +, -, *, /")


def main() -> None:
    print("Python Practice Calculator")
    try:
        first = float(input("First number: "))
        operator = input("Operator (+, -, *, /): ").strip()
        second = float(input("Second number: "))
        result = calculate(first, operator, second)
        print(f"Result: {result:g}")
    except ValueError as error:
        print(f"Input error: {error}")
    except ZeroDivisionError as error:
        print(error)


if __name__ == "__main__":
    main()

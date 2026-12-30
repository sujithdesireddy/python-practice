"""Menu-driven unit converter."""


def celsius_to_fahrenheit(value):
    return value * 9 / 5 + 32


def km_to_miles(value):
    return value * 0.621371


def kg_to_pounds(value):
    return value * 2.20462


def main():
    conversions = {
        "1": ("Celsius to Fahrenheit", celsius_to_fahrenheit),
        "2": ("Kilometres to miles", km_to_miles),
        "3": ("Kilograms to pounds", kg_to_pounds),
    }

    while True:
        print("\n1. Celsius to Fahrenheit")
        print("2. Kilometres to miles")
        print("3. Kilograms to pounds")
        print("q. Quit")
        choice = input("Choose: ").strip().lower()

        if choice == "q":
            break
        if choice not in conversions:
            print("Choose 1, 2, 3, or q.")
            continue

        try:
            value = float(input("Enter value: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        label, converter = conversions[choice]
        print(f"{label}: {converter(value):.2f}")


if __name__ == "__main__":
    main()

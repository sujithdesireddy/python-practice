"""Examples of list, dictionary, set, and generator expressions."""


def main():
    numbers = range(1, 11)
    squares = [number ** 2 for number in numbers]
    even_squares = [number ** 2 for number in numbers if number % 2 == 0]
    cube_lookup = {number: number ** 3 for number in range(1, 6)}
    unique_lengths = {len(word) for word in ["python", "data", "code", "AI"]}
    total = sum(number ** 2 for number in range(1, 101))

    print("Squares:", squares)
    print("Even squares:", even_squares)
    print("Cubes:", cube_lookup)
    print("Unique word lengths:", unique_lengths)
    print("Sum of squares 1–100:", total)


if __name__ == "__main__":
    main()

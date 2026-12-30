"""Linear search and binary search examples."""


def linear_search(values, target):
    for index, value in enumerate(values):
        if value == target:
            return index
    return -1


def binary_search(sorted_values, target):
    """Return target index or -1. Input must already be sorted."""
    low = 0
    high = len(sorted_values) - 1

    while low <= high:
        middle = (low + high) // 2
        value = sorted_values[middle]

        if value == target:
            return middle
        if value < target:
            low = middle + 1
        else:
            high = middle - 1

    return -1


def main():
    values = [3, 8, 12, 17, 24, 31, 46]
    print("Linear search:", linear_search(values, 17))
    print("Binary search:", binary_search(values, 17))
    print("Missing value:", binary_search(values, 99))


if __name__ == "__main__":
    main()

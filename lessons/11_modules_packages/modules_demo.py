"""Demonstrate importing a local module and standard-library modules."""

import math
from math_tools import square


def main():
    value = 9
    print("Square:", square(value))
    print("Square root:", math.sqrt(value))


if __name__ == "__main__":
    main()

"""A beginner-friendly number guessing game."""

import random


def play_round():
    secret = random.randint(1, 100)
    attempts_left = 7

    print("\nGuess a number between 1 and 100.")
    while attempts_left > 0:
        raw = input(f"Your guess ({attempts_left} attempts left): ").strip()
        try:
            guess = int(raw)
        except ValueError:
            print("Please enter a whole number.")
            continue

        if not 1 <= guess <= 100:
            print("Choose a number from 1 to 100.")
            continue

        if guess == secret:
            print("Correct! You guessed it.")
            return
        if guess < secret:
            print("Too low.")
        else:
            print("Too high.")
        attempts_left -= 1

    print(f"Out of attempts. The number was {secret}.")


def main():
    while True:
        play_round()
        again = input("Play again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()

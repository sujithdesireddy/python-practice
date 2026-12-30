"""A small multiple-choice quiz."""

QUESTIONS = [
    {
        "question": "Which keyword defines a function in Python?",
        "options": ["A. func", "B. def", "C. function", "D. define"],
        "answer": "B",
    },
    {
        "question": "Which type stores key-value pairs?",
        "options": ["A. list", "B. tuple", "C. dict", "D. set"],
        "answer": "C",
    },
    {
        "question": "What does len() return?",
        "options": ["A. Number of items", "B. Data type", "C. Memory size", "D. Last item"],
        "answer": "A",
    },
]


def run_quiz(questions):
    score = 0
    for number, item in enumerate(questions, start=1):
        print(f"\n{number}. {item['question']}")
        for option in item["options"]:
            print(option)

        choice = input("Your answer (A/B/C/D): ").strip().upper()
        if choice == item["answer"]:
            print("Correct!")
            score += 1
        else:
            print(f"Not quite. Correct answer: {item['answer']}")

    print(f"\nFinal score: {score}/{len(questions)}")
    return score


def main():
    print("Python Basics Quiz")
    run_quiz(QUESTIONS)


if __name__ == "__main__":
    main()

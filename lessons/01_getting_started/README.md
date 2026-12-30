# Lesson 01 — Getting Started with Python

Welcome! This lesson introduces the basic way a Python program runs and how it communicates with a person using the terminal.

## Learning goals

By the end, you should be able to:
- Run a Python file from the terminal.
- Display messages with `print()`.
- Add comments to explain code.
- Read text entered with `input()`.
- Store a value in a variable.
- Build a simple message with an f-string.

## 1. Open and run the example

From the repository's main folder, run:

```bash
python lessons/01_getting_started/hello.py
```

If `python` is not recognised on Windows, try:

```powershell
py lessons/01_getting_started/hello.py
```

## 2. Understand the program

Open `hello.py` and read it from top to bottom.

- `print("Hello")` displays text in the terminal.
- Text is written inside quotation marks.
- A line beginning with `#` is a comment; Python does not execute it.
- `input("...")` displays a prompt and waits for the user to type something.
- `name = ...` stores a value in a variable named `name`.
- `.strip()` removes spaces from the beginning and end of the entered text.
- `if` checks a condition. The indented lines below it run when that condition is true.
- An f-string such as `f"Hello, {name}"` inserts a variable's value into text.

Try changing the welcome messages and run the program again.

## 3. Experiment

Make one change at a time:
1. Change the first printed message.
2. Add another `print()` line.
3. Enter your name when prompted.
4. Press Enter without typing a name and observe the fallback message.

## 4. Practice tasks

Create your own files in the `exercises/` folder. Do these without copying the lesson:

1. Print your name, course, and one reason you want to learn Python.
2. Ask the user for their favourite programming language and print a friendly response.
3. Ask for the user's name and city, then display both in one sentence.
4. Ask for a hobby. Print a different message if the user leaves the answer blank.

## 5. Check your understanding

Before moving on, make sure you can explain:
- What does `print()` do?
- What does `input()` return?
- Why do we store input in a variable?
- What is a comment?
- What does indentation do after an `if` statement?

## Completion checklist

Only mark this lesson complete after you have run the example, changed it, and attempted the practice tasks yourself.

- [ ] Ran `hello.py` successfully.
- [ ] Changed the program and ran it again.
- [ ] Completed at least three practice tasks.
- [ ] Explained the check-your-understanding questions in your own words.

**Next lesson:** Variables and basic data types.

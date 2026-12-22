import os
import random

Words = [
    "EQUAL", "SENTENCE", "HACKCLUB", "CODE", "TERMINAL", "WORDLE", "GIT", "HOME", "VSCODE","PEOPLE", "HUMAN","AI","BIG","SMALL","WORDLE","GITHUB","REPOST","COMMITS","ERROR"
]

def score_guess(guess: str, target: str) -> list[str]:
    n = len(target)
    result = ["B"] * n
    remaining: dict[str, int] = {}

    for i in range(n):
        if guess[i] == target[i]:
            result[i] = "G"
        else:
            remaining[target[i]] = remaining.get(target[i], 0) + 1

    for i in range(n):
        if result[i] == "B" and remaining.get(guess[i], 0) > 0:
            result[i] = "Y"
            remaining[guess[i]] -=1

    return result

def print_board(history: list[tuple[str, list[str]]], word_len: int, max_attempts: int = 6) -> None:
    os.system("cls" if os.name == "nt" else "clear")
    print(f"--- Terminal's Wordle ---\n")

    for r in range(max_attempts):
        if r < len(history):
            guess, marks = history[r]
            cells = " ".join(f"[{ch}:{mark}]" for ch, mark in zip(guess, marks))
            print(f"   {r + 1}. {cells}")
        else:
            empty = " ".join("[.]" for _ in range(word_len))
            print(f"   {r + 1}. {empty}")

    print("\n G = True | Y = Maybe | B = False \n")

    if history:
        last_guess, last_marks = history[-1]
        true_place = [f"{ch}({i + 1})" for i, (ch, m) in enumerate(zip(last_guess, last_marks)) if m == "G"]
        maybe_place = [ch for ch, m in zip(last_guess, last_marks) if m == "Y"]
        false_place = [ch for ch, m in zip(last_guess, last_marks) if m == "B"]

        print("Your Results:\n")
        print("True :", ", ".join(true_place) if true_place else "none")
        print("Maybe :", ", ".join(maybe_place) if maybe_place else "none")
        print("False :", ", ".join(false_place) if false_place else "none")

def play_wordle() -> None:
    target = random.choice(Words).upper()
    word_len = len(target)
    max_attempts = 6
    history: list[tuple[str, list[str]]] = []

    while len(history) < max_attempts:
        print_board(history, word_len, max_attempts)

        while True:
            guess = input(f"Guess {len(history) + 1}/{max_attempts} ({word_len} letters) : ").strip().upper()
            if len(guess) == word_len and guess.isalpha():
                break
            print(f"Try a word with {word_len} letter")

        marks = score_guess(guess, target)
        history.append((guess, marks))

        if guess == target:
            print_board(history, word_len, max_attempts)
            print(f"Thank You For Playing. You GUessed The Word In {len(history)} tries")
            return

    print_board(history,word_len,max_attempts)
    print(f"You Didn't Guessed It, The Word Was : {target}")

if __name__ == "__main__":
    play_wordle()

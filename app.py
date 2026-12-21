import os
import random

Words = [
    "EQUAL", "SENTENCE", "HACKCLUB", "CODE", "TERMINAL", "WORDLE", "GIT", "HOME", "VSCODE","PEOPLE"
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
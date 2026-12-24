"""Pig in the terminal, you against the computer.

Written the quick way: it works, it has no tests, and it is hard to test.
"""

import random
import time

GOAL = 100
COMPUTER_HOLDS_AT = 20

scores = {"you": 0, "computer": 0}


def roll_die():
    return random.randint(1, 6)


def human_turn(roll=roll_die):
    turn_total = 0
    while True:
        answer = input(f"Your turn total is {turn_total}. Roll or hold? [r/h] ")
        if is_hold(answer):
            scores["you"] += turn_total
            print(f"You hold. Your score is {scores['you']}.")
            return
        value = roll()
        if value == 1:
            print("You rolled a 1 and lose your turn total.")
            return
        turn_total += value
        print(f"You rolled a {value}.")


def computer_turn(roll=roll_die, pause=0.5):
    turn_total = 0
    while computer_wants_to_roll(scores["computer"], turn_total):
        time.sleep(pause)  # so that you can follow what the computer does
        value = roll()
        if value == 1:
            print("The computer rolled a 1 and loses its turn total.")
            return
        turn_total += value
        print(f"The computer rolled a {value}.")
    scores["computer"] += turn_total
    print(f"The computer holds. Its score is {scores['computer']}.")


def play(roll=roll_die, pause=0.5):
    scores["you"] = 0
    scores["computer"] = 0
    print(f"Pig: the first to {GOAL} wins. A 1 loses your turn total.")
    while True:
        human_turn(roll=roll)
        if scores["you"] >= GOAL:
            print("You win!")
            return
        computer_turn(roll=roll, pause=pause)
        if scores["computer"] >= GOAL:
            print("The computer wins.")
            return
        print(f"You have {scores['you']}, the computer {scores['computer']}.")


def main():
    while True:
        play()
        if input("Play again? [y/n] ") != "y":
            print("Bye!")
            return


def is_hold(answer: str) -> bool:
    """True if the answer means hold: h, in either case. Any other answer rolls."""
    return answer.strip().lower() == "h"


def computer_wants_to_roll(score: dict, turn_total: int) -> bool:
    """True if the computer rolls again: below its limit, and holding would not reach the goal."""
    return turn_total < COMPUTER_HOLDS_AT and score + turn_total < GOAL

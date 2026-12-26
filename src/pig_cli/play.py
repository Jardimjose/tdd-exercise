"""Pig in the terminal, you against the computer.

The turns and the game get the die, the input and the output as parameters, so that tests can
replace them.
"""

import random
import time
from collections.abc import Callable

GOAL = 100
COMPUTER_HOLDS_AT = 20


def roll_die() -> int:
    """Return a random roll of a six-sided die."""
    return random.randint(1, 6)


def human_turn(
    score: int,
    roll: Callable[[], int] = roll_die,
    ask: Callable[[str], str] = input,
    say: Callable[[str], None] = print,
) -> int:
    """Play your turn and return your new score; a 1 leaves the score unchanged."""
    turn_total = 0
    while True:
        answer = ask(f"Your turn total is {turn_total}. Roll or hold? [r/h] ")
        if is_hold(answer):
            score += turn_total
            say(f"You hold. Your score is {score}.")
            return score
        value = roll()
        if value == 1:
            say("You rolled a 1 and lose your turn total.")
            return score
        turn_total += value
        say(f"You rolled a {value}.")


def computer_turn(
    score: int,
    roll: Callable[[], int] = roll_die,
    pause: float = 0.5,
    say: Callable[[str], None] = print,
) -> int:
    """Play the computer's turn and return its new score; a 1 leaves the score unchanged."""
    turn_total = 0
    while computer_wants_to_roll(score, turn_total):
        time.sleep(pause)  # so that you can follow what the computer does
        value = roll()
        if value == 1:
            say("The computer rolled a 1 and loses its turn total.")
            return score
        turn_total += value
        say(f"The computer rolled a {value}.")
    score += turn_total
    say(f"The computer holds. Its score is {score}.")
    return score


def play(
    roll: Callable[[], int] = roll_die,
    pause: float = 0.5,
    ask: Callable[[str], str] = input,
    say: Callable[[str], None] = print,
) -> str:
    """Play a whole game and return the winner, "you" or "computer"."""
    human_score = 0
    computer_score = 0
    say(f"Pig: the first to {GOAL} wins. A 1 loses your turn total.")
    while True:
        human_score = human_turn(human_score, roll=roll, ask=ask, say=say)
        if human_score >= GOAL:
            say("You win!")
            return "you"
        computer_score = computer_turn(computer_score, roll=roll, pause=pause, say=say)
        if computer_score >= GOAL:
            say("The computer wins.")
            return "computer"
        say(f"You have {human_score}, the computer {computer_score}.")


def main():
    while True:
        play()
        if input("Play again? [y/n] ") != "y":
            print("Bye!")
            return


def is_hold(answer: str) -> bool:
    """True if the answer means hold: h, in either case. Any other answer rolls."""
    return answer.strip().lower() == "h"


def computer_wants_to_roll(score: int, turn_total: int) -> bool:
    """True if the computer rolls again: below its limit, and holding would not reach the goal."""
    return turn_total < COMPUTER_HOLDS_AT and score + turn_total < GOAL

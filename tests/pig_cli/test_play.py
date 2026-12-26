"""Tests for pig_cli.play."""

# is_hold
# [x] 1. h is a hold, in either case and with spaces: h, H, " h " (parametrize)
# [x] 2. any other answer is not a hold: r, x, an empty answer (parametrize)
#
# computer_wants_to_roll
# [x] 3. rolls at the start of its turn: turn total 0
# [x] 4. rolls just below its limit: turn total 19
# [x] 5. holds at its limit: turn total 20
# [x] 6. holds below its limit when holding wins: score 95, turn total 5
# [x] 7. rolls when holding is one short of winning: score 95, turn total 4
#
# human_turn
# [x] 1. rolls add up, then hold
# [x] 2. hold at once
# [x] 3. a 1 after good rolls
#
# computer_turn
# [x] 4. rolls until its limit, then holds
# [x] 5. holds early because that reaches the goal
# [x] 6. rolls a 1
#
# play
# [x] 7. you win a whole game
# [x] 8. the computer wins a whole game

import pytest

from pig_cli.play import computer_turn, computer_wants_to_roll, human_turn, is_hold
from pig_cli.play import play as play_game


def answers(*replies):
    """A stand-in for input that gives the replies, in order, whatever it is asked."""
    queue = list(replies)
    return lambda prompt: queue.pop(0)


def dice(*values):
    """A stand-in for dice that gives the values, in order, whatever it is given."""
    queue = list(values)
    return lambda: queue.pop(0)


@pytest.mark.parametrize("answer", ["h", "H", " h "])
def test_is_hold_accepts_h_in_any_case_or_with_spaces(answer):
    assert is_hold(answer)


@pytest.mark.parametrize("answer", ["r", "x", ""])
def test_is_hold_rejects_other_answers(answer):
    assert not is_hold(answer)


def test_the_computer_holds_below_its_limit_when_holding_wins():
    assert not computer_wants_to_roll(95, 5)


def test_computer_rolls_at_start_of_turn():
    assert computer_wants_to_roll(0, 0)


def test_computer_rolls_just_below_limit():
    assert computer_wants_to_roll(0, 19)


def test_computer_holds_at_limit():
    assert not computer_wants_to_roll(0, 20)


def test_computer_rolls_when_holding_is_one_short_of_winning():
    assert computer_wants_to_roll(95, 4)


def test_your_rolls_add_up_and_a_hold_adds_them_to_your_score():
    said = []

    score = human_turn(10, roll=dice(4, 5), ask=answers("r", "r", "h"), say=said.append)

    assert score == 19
    assert said == ["You rolled a 4.", "You rolled a 5.", "You hold. Your score is 19."]


def test_human_turn_hold_at_once():
    said = []

    score = human_turn(25, roll=dice(), ask=answers("h"), say=said.append)

    assert score == 25
    assert said == ["You hold. Your score is 25."]


def test_human_turn_one_after_good_rolls():
    said = []

    score = human_turn(25, roll=dice(6, 4, 1), ask=answers("r", "r", "r"), say=said.append)

    assert score == 25
    assert said == [
        "You rolled a 6.",
        "You rolled a 4.",
        "You rolled a 1 and lose your turn total.",
    ]


def test_computer_turn_rolls_until_limit_then_holds():
    said = []

    score = computer_turn(10, roll=dice(6, 6, 6, 4), pause=0, say=said.append)

    assert score == 32
    assert said == [
        "The computer rolled a 6.",
        "The computer rolled a 6.",
        "The computer rolled a 6.",
        "The computer rolled a 4.",
        "The computer holds. Its score is 32.",
    ]


def test_computer_turn_holds_early_to_reach_goal():
    said = []

    score = computer_turn(95, roll=dice(5), pause=0, say=said.append)

    assert score == 100
    assert said == [
        "The computer rolled a 5.",
        "The computer holds. Its score is 100.",
    ]


def test_computer_turn_rolls_a_one():
    said = []

    score = computer_turn(40, roll=dice(6, 1), pause=0, say=said.append)

    assert score == 40
    assert said == [
        "The computer rolled a 6.",
        "The computer rolled a 1 and loses its turn total.",
    ]


def test_play_human_wins_whole_game():
    said = []
    replies = ["r"] * 17 + ["h"]
    rolls = [6] * 17

    winner = play_game(roll=dice(*rolls), pause=0, ask=answers(*replies), say=said.append)

    assert winner == "you"
    assert said[0] == "Pig: the first to 100 wins. A 1 loses your turn total."
    assert said[-2:] == ["You hold. Your score is 102.", "You win!"]


def test_play_computer_wins_whole_game():
    said = []
    replies = ["r"] * 5
    rolls = [
        1,
        6,
        6,
        6,
        6,
        1,
        6,
        6,
        6,
        6,
        1,
        6,
        6,
        6,
        6,
        1,
        6,
        6,
        6,
        6,
        1,
        6,
    ]

    winner = play_game(roll=dice(*rolls), pause=0, ask=answers(*replies), say=said.append)

    assert winner == "computer"
    assert said[-2:] == ["The computer holds. Its score is 102.", "The computer wins."]

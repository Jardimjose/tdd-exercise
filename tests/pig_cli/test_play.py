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
import pytest

from pig_cli.play import computer_wants_to_roll, is_hold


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

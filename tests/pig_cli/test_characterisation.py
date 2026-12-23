"""Characterisation tests for pig_cli: they pin down what the game does today, bugs and all."""

# The test list. Tick off each item as it turns green, [ ] to [x]:
#
# [x] 1. you roll and hold, then the computer rolls to its limit
# [x] 2. you roll a 1 and lose your turn total, and it is the computer's turn
# [x] 3. the computer rolls a 1 and loses its turn total, and it is your turn
# [x] 4. any answer but h rolls: x, an empty answer (parametrize)
# [x] 5. h in either case and with spaces holds: H, " h " (parametrize)
# [x] 6. you win with 17 sixes and a hold, and n to "Play again?" quits
# [x] 7. the computer holds below its limit when that wins: four turns of four sixes, then one six
# [x] 8. y to "Play again?" starts a new game
# [x] 9. which answers to "Play again?" quit: n, Y, yes, an empty answer (parametrize)
# [x] 10. coverage of play.py is 100 %, lines and branches

import contextlib
import io

import pytest

from pig_cli.play import main


@pytest.fixture
def run(monkeypatch, capsys):
    """Run the game with the answers and dice until the answers run out; return the output."""

    def run_game(answers: list[str], dice: list[int]) -> str:
        monkeypatch.setattr("sys.stdin", io.StringIO("".join(f"{a}\n" for a in answers)))
        rolls = iter(dice)
        monkeypatch.setattr("random.randint", lambda a, b: next(rolls))
        monkeypatch.setattr("time.sleep", lambda seconds: None)
        with contextlib.suppress(EOFError):
            main()
        return capsys.readouterr().out

    return run_game


def test_you_roll_and_hold_then_the_computer_rolls_to_its_limit(run):
    output = run(["r", "r", "h"], [4, 5, 6, 6, 6, 4])

    assert output == (
        "Pig: the first to 100 wins. A 1 loses your turn total.\n"
        "Your turn total is 0. Roll or hold? [r/h] You rolled a 4.\n"
        "Your turn total is 4. Roll or hold? [r/h] You rolled a 5.\n"
        "Your turn total is 9. Roll or hold? [r/h] You hold. Your score is 9.\n"
        "The computer rolled a 6.\n"
        "The computer rolled a 6.\n"
        "The computer rolled a 6.\n"
        "The computer rolled a 4.\n"
        "The computer holds. Its score is 22.\n"
        "You have 9, the computer 22.\n"
        "Your turn total is 0. Roll or hold? [r/h] "
    )


def test_you_roll_a_one_loses_turn_total_and_computer_turn_starts(run):
    output = run(["r", "r"], [4, 1, 6, 6, 6, 4])

    assert output == (
        "Pig: the first to 100 wins. A 1 loses your turn total.\n"
        "Your turn total is 0. Roll or hold? [r/h] You rolled a 4.\n"
        "Your turn total is 4. Roll or hold? [r/h] You rolled a 1 and lose your turn total.\n"
        "The computer rolled a 6.\n"
        "The computer rolled a 6.\n"
        "The computer rolled a 6.\n"
        "The computer rolled a 4.\n"
        "The computer holds. Its score is 22.\n"
        "You have 0, the computer 22.\n"
        "Your turn total is 0. Roll or hold? [r/h] "
    )


def test_computer_rolls_a_one_loses_turn_total_and_your_turn_starts(run):
    output = run(["r", "h", "r"], [5, 1, 3])

    assert output == (
        "Pig: the first to 100 wins. A 1 loses your turn total.\n"
        "Your turn total is 0. Roll or hold? [r/h] You rolled a 5.\n"
        "Your turn total is 5. Roll or hold? [r/h] You hold. Your score is 5.\n"
        "The computer rolled a 1 and loses its turn total.\n"
        "You have 5, the computer 0.\n"
        "Your turn total is 0. Roll or hold? [r/h] You rolled a 3.\n"
        "Your turn total is 3. Roll or hold? [r/h] "
    )


@pytest.mark.parametrize("answer", ["x", ""])
def test_any_answer_but_h_rolls(run, answer):
    output = run([answer, "h"], [6, 6, 6, 6, 4])

    assert output == (
        "Pig: the first to 100 wins. A 1 loses your turn total.\n"
        "Your turn total is 0. Roll or hold? [r/h] You rolled a 6.\n"
        "Your turn total is 6. Roll or hold? [r/h] You hold. Your score is 6.\n"
        "The computer rolled a 6.\n"
        "The computer rolled a 6.\n"
        "The computer rolled a 6.\n"
        "The computer rolled a 4.\n"
        "The computer holds. Its score is 22.\n"
        "You have 6, the computer 22.\n"
        "Your turn total is 0. Roll or hold? [r/h] "
    )


@pytest.mark.parametrize("answer", ["H", " h "])
def test_h_in_either_case_and_with_spaces_holds(run, answer):
    output = run(["r", answer], [5, 6, 6, 6, 4])

    assert output == (
        "Pig: the first to 100 wins. A 1 loses your turn total.\n"
        "Your turn total is 0. Roll or hold? [r/h] You rolled a 5.\n"
        "Your turn total is 5. Roll or hold? [r/h] You hold. Your score is 5.\n"
        "The computer rolled a 6.\n"
        "The computer rolled a 6.\n"
        "The computer rolled a 6.\n"
        "The computer rolled a 4.\n"
        "The computer holds. Its score is 22.\n"
        "You have 5, the computer 22.\n"
        "Your turn total is 0. Roll or hold? [r/h] "
    )


def test_you_win_with_seventeen_sixes_and_hold_then_quit(run):
    answers = ["r"] * 17 + ["h", "n"]
    dice = [6] * 17

    output = run(answers, dice)

    assert "You hold. Your score is 102.\nYou win!\nPlay again? [y/n] Bye!\n" in output


def test_computer_holds_below_limit_when_winning(run):
    # 4 turns of 4 sixes = 96 for computer; 5th turn rolls one 6 -> 102 >= 100.
    # Each human turn rolls 1 so the computer gets the next turn.
    answers = ["r", "r", "r", "r", "r", "n"]
    dice = [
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

    output = run(answers, dice)

    assert "The computer holds. Its score is 96.\n" in output
    assert (
        "The computer holds. Its score is 102.\nThe computer wins.\nPlay again? [y/n] Bye!\n"
    ) in output


def test_y_to_play_again_starts_new_game(run):
    one_win_answers = ["r"] * 17 + ["h"]
    one_win_dice = [6] * 17
    answers = one_win_answers + ["y"] + one_win_answers + ["n"]
    dice = one_win_dice + one_win_dice

    output = run(answers, dice)

    assert output.count("Pig: the first to 100 wins. A 1 loses your turn total.\n") == 2
    assert output.endswith("Bye!\n")


@pytest.mark.parametrize("answer", ["n", "Y", "yes", ""])
def test_play_again_quit_answers(run, answer):
    answers = ["r"] * 17 + ["h", answer]
    dice = [6] * 17

    output = run(answers, dice)

    assert output.endswith("Bye!\n")

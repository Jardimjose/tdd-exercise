"""Tests for pig.game."""

import pytest

from pig.game import PigGame

# Test list
# New game:
#   [ ] First player starts
#   [ ] Scores start at zero
#   [ ] Turn total starts at zero
#   [ ] New game is not over and has no winner
#   [ ] Default goal is 100 when none is given
#   [ ] Goal of 1 is allowed
# Rolling:
#   [ ] Roll returns the die value
#   [ ] Roll from 2 to 6 adds to turn total and keeps current player
#   [ ] Multiple rolls in a turn add up in turn total without changing score
#   [ ] Rolling a 1 resets turn total to zero, keeps score unchanged, and passes turn
# Holding:
#   [ ] Hold adds turn total to current player's score and resets turn total to zero
#   [ ] Hold without any roll keeps score at zero and passes turn
#   [ ] Hold passes turn to next player when game is not won
# Taking turns:
#   [ ] Turn goes round to the first player again (2, 3, and 4 players)
# Winning / game over:
#   [ ] Score above goal on hold wins game and sets winner
#   [ ] Score exactly at goal on hold wins game and sets winner (bug edge case)
#   [ ] Rolling after game is over raises RuntimeError
#   [ ] Holding after game is over raises RuntimeError
# Games that cannot be created:
#   [ ] Fewer than 2 players raises ValueError (1 player and 0 players)
#   [ ] Duplicate player names raise ValueError
#   [ ] Goal less than 1 raises ValueError


@pytest.fixture
def game():
    """A two-player game with a low goal, so that a few rolls can win it."""
    return PigGame(["Ada", "Bo"], goal=20)


def test_the_first_player_starts(game):
    assert game.player == "Ada"


def test_the_scores_start_at_zero(game):
    assert game.scores == {"Ada": 0, "Bo": 0}


def test_a_new_game_is_not_over(game):
    assert not game.is_over()


def test_the_goal_is_100_when_none_is_given():
    game = PigGame(["Ada", "Bo"])

    assert game.goal == 100

"""Computer players for Pig."""

from pig.game import PigGame


class HoldAt:
    """A strategy that rolls until a turn total limit or a winning hold is reached."""

    def __init__(self, limit: int = 20) -> None:
        """Create a strategy that holds at limit points, or earlier if holding wins."""
        self.limit = limit

    def wants_to_roll(self, game: PigGame | None = None) -> bool:
        """Return True if the current player should roll again, False to hold."""
        reached_the_limit = game.turn_total >= self.limit
        holding_wins = game.scores[game.player] + game.turn_total >= game.goal
        return not (reached_the_limit or holding_wins)


def play_turn(game, strategy: HoldAt) -> list[int]:
    """Play the current player's turn using strategy."""
    rolls: list[int] = []
    while strategy.wants_to_roll(game):
        value = game.roll()
        rolls.append(value)
        if value == 1:
            return
    if not game.is_over():
        game.hold()
    return rolls

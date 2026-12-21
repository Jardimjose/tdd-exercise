"""Let two computer players play many games of Pig, and count the wins."""

from pig.computer import HoldAt, play_turn
from pig.game import PigGame

GAMES = 1000
LIMITS = (20, 25)


def main() -> None:
    wins = {limit: 0 for limit in LIMITS}
    for n in range(GAMES):
        limits = LIMITS if n % 2 == 0 else LIMITS[::-1]
        players = {f"hold at {limit}": HoldAt(limit) for limit in limits}
        game = PigGame(list(players))
        while not game.is_over():
            play_turn(game, players[game.player])
        wins[players[game.winner].limit] += 1
    print(wins)


if __name__ == "__main__":
    main()

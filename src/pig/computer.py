"""Computer players for Pig."""


class HoldAt:
    def __init__(self, limit=20):
        self.limit = limit

    def wants_to_roll(self, game):
        if game.scores[game.player] + game.turn_total >= game.goal:
            return False
        return game.turn_total < self.limit

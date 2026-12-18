import pytest


class FakeDie:
    """A stand-in for dice.Die whose rolls are given in advance."""

    def __init__(self, *values: int) -> None:
        self.values = list(values)

    def roll(self) -> int:
        return self.values.pop(0)


@pytest.fixture
def fake_die():
    """Make a die that rolls the given values: fake_die(6, 6, 1)."""
    return FakeDie

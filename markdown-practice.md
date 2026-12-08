# The dice example

## What it does

The dice script rolls 5 dice. It then takes the rolled number of each die and sums them together to give you a total of the values of the dice. Though, in order to do this, it needs a few things to be set up first in the file `dice.py`.

First, what the [`Die`](src/dice/dice.py) class does:

- initialises an object, in this case a *die*, with 6 sides by default and a random generator
- It then initialises its variables to the parameters passed in the constructor
- The class also holds a method `Die.roll()` that uses the random generator to create a number between 1 and the number of sides

`Die` is responsible for creation of a type of die, determining how many sides it has, and it also holds its own value that has been rolled.

Second, what the [`Hand`](src/dice/dice.py) class does:

- initialises an object where there are only 5 `Die` by default, but also uses a random generator
- it then creates a list of `Die`, as many as the parameter `count` says, and passes the same random generator to every die.
- The roll function rolls each die inside of the list of `Die`
- `Hand.total()` sums the value of each rolled die that was output from the `roll()` method.

The `Die` class is responsible for keeping track of how many *dice* are being rolled and summed.

The `Hand` class is then used in [`__main__.py`](src/dice/__main__.py), where it is run and the output is displayed to the user.

## The code

The following is the part of the code that I found to be interesting: the constructor `Die.__init__` in [`src/dice/dice.py`](src/dice/dice.py). It is called by `Hand.__init__` in the same file, which [`src/dice/__main__.py`](src/dice/__main__.py) uses, and by the tests in [`tests/dice/test_dice.py`](tests/dice/test_dice.py).

```python
def __init__(self, sides: int = 6, rng: random.Random | None = None) -> None:
    if sides < 2:
        raise ValueError(f"a die needs at least 2 sides, got {sides}")
    self.sides = sides
    self._rng = rng or random.Random()
    self.value: int | None = None
```

What this does is that it initialises the actual number of sides that the die should have. By default it sets the die to a standard six-sided die. The constructor also says that it expects a `random.Random` object or `None`, and it then sets its own variables to what these values are. If there is a random object, it will use it; otherwise, it will use its own random generator.

The tests use a fixed random instead of a new random object every time, to make the testing predictable and easier to understand. This way, when we test a total for example or number of sides, we can control what we expect and what it should be much more easily than if it was just a pure random value every test.

## Measurements

We measure the metrics by running the following command:

```bash
uv run poe metrics
```

| Method          | Cyclomatic | Cognitive |
|-----------------|-----------:|----------:|
| `Die.__init__`  |   3        |    2      |
| `Die.roll`      |   1        |    0      |
| `Hand.__init__` |   3        |    1      |
| `Hand.roll`     |   2        |    0      |
| `Hand.total`    |   3        |    1      |

By viewing the metrics in the above table we can see that the complexity of the code is rather low, visible by the low scores, where lower is better.

We can see that `Die.__init__` is the most complex in both cyclomatic and cognitive complexity, since it contains an `if` statement as well as the *or* condition for the `_rng` variable which needs to check if the first `rng`parameter is present or not. 

## Test coverage

In the coverage report in Figure 1 we can see that all the methods from `dice.py` ran while the tests ran, and that no line is red. It's important to mention that coverage only shows that the lines ran, not that they were checked: that comes from the `assert`s in the tests.

![Coverage report for the dice package: every line is run by a test](img/coverage.png)

*Figure 1. The HTML coverage report for `src/dice/dice.py`: 19 statements, none missed, and a green bar on every line, including the `ValueError` on line 11.*

## Diagrams

```mermaid
classDiagram
  Hand *-- Die
  class Die {
    +int sides
    +int value
    +roll() int
  }
  class Hand {
    +list dice
    +roll() list
    +total() int
  }
```

```mermaid
flowchart TD
  A[uv run python -m dice] --> B["main()"]
  B --> C["Hand(): makes 5 Die objects"]
  C --> D["hand.roll()"]
  D --> E["Die.roll() for each die: rng.randint(1, 6)"]
  E --> F["hand.total(): sums the values"]
  F --> G["print: You rolled: 1 5 6 1 6 = 19"]
```
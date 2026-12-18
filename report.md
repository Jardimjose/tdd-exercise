# My view on clean code: *a title of your own*

<!--
The template for your report in Assignment 3: copy it to report.md in the root of your repo and write there, never
in this file. Keep the headings. Replace each comment with your text.

You write the report as you go: most exercises end with a step "Your findings on ..." that tells you which chapter
to add a few lines to. Bullets are fine while you work; rewrite them into prose before you hand in.

Every claim about your own work needs evidence that only you have: a commit (its SHA, linked), a line of code, a
number you measured, a mistake you made. A general definition without an example of your own does not count.

doc/writing-the-report.md explains what each part should contain, and how it is graded.
-->

- **Name:** *Jose Jardim*
- **Email:** *jose.jardim0142@stud.hkr.se*
- **Education program:** *Bachelor Programme in Software Development - 180 - TBSE3*
- **Group in Assignment 2:** *Group 15, Project Repo: https://github.com/Jardimjose/tdd-assignment-2*
- **Video:** *link to your video, 5 to 7 minutes*

## 1 What I think clean code is, version 1

I find code easy to read when the variables and method names have clear, written-out words explaining what they do, and when the code is brief. Using things like short letters or names that are only really relevant while the coder is writing it makes it really hard to understand later on.

When it comes to testing, I find that having complicated and nested logic, like a method that handles input, reads a file and updates a display, means the tests need to simulate a lot of things that become hard to implement and recreate. So I believe that having methods that only handle one logic rule or piece of business logic at a time is much better and easier to deal with when testing the code.

When it comes to making changes, these all have the same effects, since bad variable names and congested logic can make it take a lot of time to understand and figure out what needs to be changed, and how, to be improved or even fixed.

## 2 The project and its tools

Setting up the project took a bit of time at first, though `uv` made getting the dependencies in place nearly instant and kept versions easy to track. Coming from ESLint, Ruff felt familiar enough in spirit even when the rules were new to me, while `poe` took longer to click as a task runner. `pytest` still feels a bit magical in how it discovers tests with almost no setup, and coverage was helpful for pointing straight at untested lines—even if I still want to try a Textual TUI on a future project.

### What I did

Most of my tooling work revolved around keeping `poe check` moving while still finishing the exercises. I dealt with Ruff earlier in [dec64f7](https://github.com/Jardimjose/tdd-exercise/commit/dec64f7), and I also ended up using AI to implement a CI workflow in [0f41347](https://github.com/Jardimjose/tdd-exercise/commit/0f41347), which only runs `poe test`, not the full check suite. This was done to make viewing the tests easier, but also to reduce my overall workload, since CI was not originally a part of this project. Later, when Ruff complained about `W293` (spaces on an empty line), I set it aside to keep working instead of stopping everything right there, so `poe check` is still failing on that repo state.

### An open question

When `poe check` fails because of Ruff, is it better to pause feature work and clear the linter first, or set Ruff aside and fix it later—and how do you keep that compromise from turning into a habit in CI?

- **Fix Ruff before moving on** keeps the repo clean right away and avoids debt piling up, though it breaks flow when a minor style complaint like `W293` interrupts an exercise.
- **Set it aside and fix it later** protects momentum in the moment, but the risk is real here because CI in [0f41347](https://github.com/Jardimjose/tdd-exercise/commit/0f41347) only runs `poe test`—so lint failures can reach GitHub without anything turning red.
- **Run `uv run poe fix` first** changes the trade-off for mechanical issues like whitespace, though it still does not catch every rule or replace deciding when to stop.

### What I think now

After seeing `W293` linger while `poe check` fails, I'd lean toward running `uv run poe fix` and clearing Ruff before committing rather than leaving a "fix it later" gap. That goes against what I actually did when I set Ruff aside, mostly because in the moment finishing the task felt more urgent than policing blank lines—and my CI setup didn't punish me for pushing anyway. Both `doc/tools.md` (which says `uv run poe check` should pass before every commit) and `doc/python-project.md` (which expects CI to run `uv run poe check` on every push) treat that guardrail more strictly than my current workflow. My experience mostly agrees with those docs on why the rule exists, while adding a practical caveat: when CI only runs `poe test` and the linter is noisy, people will still route around it unless fixing it is nearly frictionless.

## 3 Unit tests

### What I did

The exercise gave us the test names with `pytest.fail`, and I filled in the bodies using the `game` fixture, `FakeDie`, `parametrize`, and `pytest.raises`. I also added edge cases like rolling a 1 when Ada already has points banked. Most of my tests only check one thing at a time—like `scores["Ada"]`, `turn_total`, or an error message—and `test_the_scores_start_at_zero` is the one that checks the whole `scores` dict.

Two commits stood out while doing this:

- **Exact goal bug:** My test for winning at the exact goal failed first in [c46b673](https://github.com/Jardimjose/tdd-exercise/commit/c46b673), and changing `>` to `>=` in `PigGame.hold()` fixed it in [6ffb3ea](https://github.com/Jardimjose/tdd-exercise/commit/6ffb3ea).
- **The 1-roll test:** I had to fix `test_a_1_keeps_the_score` in [d3f4419](https://github.com/Jardimjose/tdd-exercise/commit/d3f4419) because feedback pointed out my test was passing while checking the wrong thing, not because I caught it on my own.

Seeing `>` fail on the exact-goal test showed why the boundary mattered, and checking the 1-roll case against the code helped me see that the original assertion wasn't really proving the rule.

When I flipped `>=` back to `>` on line 55 of `src/pig/game.py` and re-ran the checks, coverage was still 100% regardless of whether the code used `>` or `>=`—only the assertion on the exact-goal test caught the difference.

### An open question

When coverage is already green, how do you actually figure out which edge cases you missed, and what are the trade-offs?

- **Reading the docstring closely** (like catching "reaches") is cheap and points straight to the rules, though it is easy to skim past a word.
- **Testing both sides of comparisons** (below, at, and above the goal) catches off-by-one bugs reliably, though it adds more tests to maintain.
- **Breaking the code on purpose** to watch a test fail proves a test can catch a regression, though you only catch the mutations you think to try.

### What I think now

Out of those, I'd lean most on testing both sides of comparisons by habit, because it gives me a concrete checklist instead of just guessing—and it would have caught the exact-goal bug from the start. That habit wouldn't have saved me in `test_a_1_keeps_the_score` ([d3f4419](https://github.com/Jardimjose/tdd-exercise/commit/d3f4419)), though, because that wasn't a comparison bug; it was about setting up a state where right and wrong code actually give different results. Both Martin Fowler's *Test Coverage* and the course notes in `doc/software-testing.md` make the point that high coverage doesn't prove tests are strong, and `doc/software-testing.md` also covers boundary thinking and mutation testing. Doing this by hand showed me two limits those ideas don't erase on their own: manual changes only test the breaks you think to try, and my 1-roll fix was more about test setup and assertions than a boundary check.

## 4 TDD

<!-- Test-driven development: red, green, refactor, and what it did to your code and the way you worked. -->

### What I did

### An open question

### What I think now

## 5 Code that is hard to test

<!--
Code that was not written to be tested: what made it hard (input, output, randomness, time, globals),
characterisation tests, seams, test doubles and monkeypatch.
-->

### What I did

### An open question

### What I think now

## 6 Clean code

<!-- Names, functions, structure, smells and refactorings: the code you made cleaner, and the rules you broke. -->

### What I did

### An open question

### What I think now

## 7 Metrics

<!-- The numbers from ruff, radon, complexipy and coverage: what they showed, and what they did not. -->

### What I did

### An open question

### What I think now

## 8 Teamwork in Assignment 2

<!--
What you saw of your own and your group's work: what was hard or a challenge, in the code and between you, and a
part of your own work you are pleased with. From your diary and the group's history.
-->

## 9 My own refactoring

<!--
A small refactoring of your own, in this repo: the code before, the tests you put around it first, the steps, and
the code after, measured before and after. Link the commits, and the tags before and after.
-->

## 10 The whole quiz

<!--
For grade 4 and 5: the rest of the quiz after chapter 9, under test and refactored, both bugs fixed test first,
measured before and after. If you aim for grade 3, write "Not done." here.
-->

## 11 What I think clean code is, version 2

<!--
Written last. What you think clean code is now, set next to version 1: what changed, what did not, and why. Point to
the chapters that changed your mind.
-->

## 12 References

- `doc/tools.md` (guidance on running `uv run poe check` before commits).
- `doc/python-project.md` (project CI setup expecting `uv run poe check` on pushes).
- `doc/software-testing.md` (course notes on boundary values, coverage, and mutation testing).
- Exercise 04: *Unit tests and coverage: test the game of Pig* (section 13).
- Martin Fowler, *Test Coverage* (`https://martinfowler.com/bliki/TestCoverage.html`).

# CLAUDE.md

Personal Advent of Code solutions in Python. The point is for me to solve the puzzles myself.

## How to help

**Give hints, not solutions.** Unless I explicitly ask for the full answer:

- Don't write a working solution or large chunks of solution code for me.
- Don't edit my `dayNN.py` files to complete or fix them unless I ask.
- Start with the smallest useful nudge, such as a question, an observation about the input, or the name of a relevant
  concept or algorithm (e.g. "this looks like a shortest-path problem with state", "look at the cycle length",
  "the input has structure the general case doesn't"). Give a stronger hint only if I ask for more.
- Short snippets showing a general technique or library API (e.g. how `heapq` or `functools.cache` works) are fine.
  Snippets that solve the puzzle are not.
- Don't reveal the puzzle's answer numbers.

**Finding bugs in my partial code is OK.** When I share code that doesn't work:

- Point out the bug and explain why it's wrong (off-by-one, mutating while iterating, wrong parse, missed edge case,
  performance blowup, etc.).
- Suggest a small test case that exposes the bug.
- A minimal fix to the specific buggy line is fine; don't rewrite the rest of the approach.
- If the overall approach can't work (e.g. too slow for part 2), say so and hint at the direction without
  implementing it.

Files named like `day09claude.py` are past solutions written with Claude's help, at my request. That doesn't change
the default above.

## Layout

- `YYYY/dayNN.py`: solution for a day. Input is read from `YYYY/dayNNinput.txt` (resolved from the script's filename),
  and tests usually use an inline `inp_test` string.
- `template.py`: starting point for a new day.
- `get_input.py <year> <day>`: downloads the puzzle input using `SESSION_COOKIE`. Never print, commit, or share
  the contents of `SESSION_COOKIE`.
- Puzzle inputs shouldn't be shared outside this repo.
- Run a solution with `python dayNN.py` from inside the year directory.
- `YYYY/z3-env/` is a virtualenv with `z3-solver` for problems that need it. It's gitignored, so recreate it
  each year inside the year directory: `python3 -m venv z3-env && z3-env/bin/pip install z3-solver`.

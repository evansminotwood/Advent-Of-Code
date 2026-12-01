# Advent of Code 2026

🎄 My solutions to [Advent of Code 2026](https://adventofcode.com/2026), in Python.

They're run, timed and complexity-checked with [aoc-runner](https://github.com/evansminotwood/Advent-Of-Code-Solution-Runner), a CLI I built for this: it downloads and caches each input, times both parts, and estimates each solution's Big-O from real runtimes.

## Progress

| Day | Puzzle | Part 1 | Part 2 | Empirical Big-O (P1 / P2) |
|----:|--------|:------:|:------:|---------------------------|
| 1 | [Day 1](https://adventofcode.com/2026/day/1) | | | |

## Running

Requires [uv](https://docs.astral.sh/uv/).

```bash
uv sync
uv run aoc configure     # session cookie + contact email, stored outside the repo
uv run aoc run           # latest day
uv run aoc run --day 1   # a specific day
uv run aoc run --all     # every day
uv run aoc new 2         # start the next day
```

Puzzle inputs aren't committed: Advent of Code asks that they not be shared. `aoc` downloads them on first run into `2026/inputs/`.

To pick up a newer version of the runner: `uv lock --upgrade-package aoc-runner`.

## Layout

```
2026/
  solutions/dayNN.py   # part1(data) and part2(data)
  inputs/dayNN.txt     # git-ignored
```

## License

[MIT](LICENSE)

# Advent of Code

🎄 My solutions to every year of [Advent of Code](https://adventofcode.com), in Python, one folder per year.

They're run, timed and complexity-checked with [aoc-runner](https://github.com/evansminotwood/Advent-Of-Code-Solution-Runner), a CLI I built for this: it downloads and caches each input, times both parts, and estimates each solution's Big-O from real runtimes.

## Progress

### 2026

| Day | Puzzle | Part 1 | Part 2 |
|----:|--------|:------:|:------:|
| 1 | [Day 1](https://adventofcode.com/2026/day/1) | ⭐ | ⭐ |
| 2 | [Day 2](https://adventofcode.com/2026/day/2) | ⭐ | ⭐ |

### 2025

| Day | Puzzle | Part 1 | Part 2 |
|----:|--------|:------:|:------:|
| 1 | [Day 1](https://adventofcode.com/2025/day/1) | ⭐ | ⭐ |
| 2 | [Day 2](https://adventofcode.com/2025/day/2) | ⭐ | ⭐ |
| 3 | [Day 3](https://adventofcode.com/2025/day/3) | ⭐ | ⭐ |
| 4 | [Day 4](https://adventofcode.com/2025/day/4) | ⭐ | ⭐ |
| 5 | [Day 5](https://adventofcode.com/2025/day/5) | ⭐ | ⭐ |
| 6 | [Day 6](https://adventofcode.com/2025/day/6) | ⭐ | ⭐ |
| 7 | [Day 7](https://adventofcode.com/2025/day/7) | ⭐ | ⭐ |

## Running

Requires [uv](https://docs.astral.sh/uv/).

```bash
uv sync
uv run aoc configure     # session cookie + contact email, stored outside the repo
uv run aoc run                       # latest day of the latest year
uv run aoc run --day 1               # a specific day of the latest year
uv run aoc run --year 2015 --day 1   # a specific day of a specific year
uv run aoc run --year 2015 --all     # every day of a year
uv run aoc run --day 1 --submit      # run, then submit the highest part with an answer
uv run aoc run --day 1 --submit 2    # submit a specific part
uv run aoc new 2                     # start a day this year
uv run aoc new 1 --year 2015         # start a day in a past year
```

Puzzle inputs aren't committed: Advent of Code asks that they not be shared. `aoc` downloads them on first run into `<year>/inputs/`.

To pick up a newer version of the runner: `uv lock --upgrade-package aoc-runner`.

## Layout

```
<year>/
  solutions/dayNN.py   # part1(data) and part2(data)
  inputs/dayNN.txt     # git-ignored
  inputs/dayNN.answers.json  # answers already submitted and their verdicts, git-ignored
breakdown/<year>.md    # runtime and Big-O of every solution that year
```

## License

[MIT](LICENSE)

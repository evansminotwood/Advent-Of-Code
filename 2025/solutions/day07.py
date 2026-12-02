"""Advent of Code 2025 Day 7: https://adventofcode.com/2025/day/7"""
from collections import Counter

EXAMPLE = [
    ".......S.......",
    "...............",
    ".......^.......",
    "...............",
    "......^.^......",
    "...............",
    ".....^.^.^.....",
    "...............",
    "....^.^...^....",
    "...............",
    "...^.^...^.^...",
    "...............",
    "..^...^.....^..",
    "...............",
    ".^.^.^.^.^...^.",
    "...............",
]


def parse(data: str):
    return data.splitlines()


def part1(data: str):
    grid = parse(data)
    # Track which columns have a beam; a set merges beams that land in the same column.
    beams = {grid[0].index("S")}
    splits = 0
    for row in grid[1:]:
        next_beams = set()
        for col in beams:
            if row[col] == "^":
                splits += 1
                next_beams |= {col - 1, col + 1}
            else:
                next_beams.add(col)
        beams = next_beams
    return splits


def part2(data: str):
    grid = parse(data)
    # Track how many timelines reach each column; a splitter sends its full count both ways.
    timelines = Counter({grid[0].index("S"): 1})
    for row in grid[1:]:
        next_timelines = Counter()
        for col, count in timelines.items():
            if row[col] == "^":
                next_timelines[col - 1] += count
                next_timelines[col + 1] += count
            else:
                next_timelines[col] += count
        timelines = next_timelines
    return timelines.total()

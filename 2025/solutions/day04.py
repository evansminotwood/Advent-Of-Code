"""Advent of Code 2025 Day 4: https://adventofcode.com/2025/day/4"""


def parse(data: str):
    return {(r, c) for r, line in enumerate(data.splitlines()) for c, ch in enumerate(line) if ch == "@"}


def neighbours(rolls, r, c):
    return sum((r + dr, c + dc) in rolls for dr in (-1, 0, 1) for dc in (-1, 0, 1) if dr or dc)


def accessible(rolls):
    return {roll for roll in rolls if neighbours(rolls, *roll) < 4}


def part1(data: str):
    parsed = parse(data)
    return len(accessible(parsed))


def part2(data: str):
    rolls = parse(data)
    removed = 0
    while reachable := accessible(rolls):
        rolls -= reachable
        removed += len(reachable)
    return removed

"""Advent of Code 2026 Day 2: https://adventofcode.com/2026/day/2"""
from collections import Counter


COLORS = "roygbv"


def parse(data: str):
    return [COLORS.index(c) for c in data.strip()]


def part1(data: str):
    parsed = parse(data)
    current = 0  # start on red
    distance = 0
    for target in parsed:
        steps = (target - current) % 6
        # Already on that colour means going all the way round to the next one.
        if steps == 0:
            distance += 6
        else:
            distance += steps
        current = target
    return distance


def part2(data: str):
    parsed = parse(data)
    remaining = Counter(parsed)
    current = 0  # start on red
    distance = 0
    for _ in parsed:
        # Try colours from furthest to nearest: same colour is 6 away, the one behind it 5, and so on.
        for back in range(6):
            target = (current - back) % 6
            if remaining[target]:
                remaining[target] -= 1
                distance += 6 - back
                current = target
                break
    return distance

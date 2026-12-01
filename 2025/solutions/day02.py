"""Advent of Code 2025 Day 2: https://adventofcode.com/2025/day/2"""


def parse(data: str):
    return [tuple(map(int, r.split("-"))) for r in data.strip().split(",")]


def part1(data: str):
    parsed = parse(data)
    total = 0
    for start, end in parsed:
        for n in range(start, end + 1):
            s = str(n)
            half = len(s) // 2
            if s[:half] == s[half:]:
                total += n
    return total


def part2(data: str):
    parsed = parse(data)
    total = 0
    for start, end in parsed:
        for n in range(start, end + 1):
            s = str(n)
            # s is a repeated block only if it shows up inside s+s without its first and last characters.
            if s in (s + s)[1:-1]:
                total += n
    return total

"""Advent of Code 2025 Day 3: https://adventofcode.com/2025/day/3"""


def parse(data: str):
    return [[int(c) for c in line] for line in data.splitlines()]


def max_joltage(bank, count):
    # Greedily pick each digit as the largest one that still leaves enough batteries for the rest.
    joltage = 0
    start = 0
    for remaining in range(count, 0, -1):
        window = bank[start : len(bank) - remaining + 1]
        digit = max(window)
        start += window.index(digit) + 1
        joltage = joltage * 10 + digit
    return joltage


def part1(data: str):
    parsed = parse(data)
    return sum(max_joltage(bank, 2) for bank in parsed)


def part2(data: str):
    parsed = parse(data)
    return sum(max_joltage(bank, 12) for bank in parsed)

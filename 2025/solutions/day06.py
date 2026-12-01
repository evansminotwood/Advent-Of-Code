"""Advent of Code 2025 Day 6: https://adventofcode.com/2025/day/6"""
from math import prod

PART2_TEST = [
    "123 328  51 64 ",
    " 45 64  387 23 ",
    "  6 98  215 314",
    "*   +   *   +",
]


def parse(data: str):
    lines = data.splitlines()
    width = max(len(line) for line in lines)
    lines = [line.ljust(width) for line in lines]

    # Problems are separated by columns that are blank on every line.
    # Each problem keeps its raw digit rows so each part can read the numbers its own way.
    problems = []
    start = 0
    for col in range(width + 1):
        if col == width or all(line[col] == " " for line in lines):
            if col > start:
                block = [line[start:col] for line in lines]
                problems.append((block[:-1], block[-1].strip()))
            start = col + 1
    return problems


def solve(numbers, op):
    return sum(numbers) if op == "+" else prod(numbers)


def part1(data: str):
    parsed = parse(data)
    # Each row is a number.
    return sum(solve([int(row) for row in rows], op) for rows, op in parsed)


def part2(data: str):
    parsed = parse(data)
    # Each column is a number, read top to bottom.
    return sum(solve([int("".join(col)) for col in zip(*rows)], op) for rows, op in parsed)

"""Advent of Code 2025 Day 6: https://adventofcode.com/2025/day/6"""
from math import prod


def parse(data: str):
    lines = data.splitlines()
    width = max(len(line) for line in lines)
    lines = [line.ljust(width) for line in lines]

    # Problems are separated by columns that are blank on every line.
    problems = []
    start = 0
    for col in range(width + 1):
        if col == width or all(line[col] == " " for line in lines):
            if col > start:
                block = [line[start:col] for line in lines]
                numbers = [int(row) for row in block[:-1]]
                problems.append((numbers, block[-1].strip()))
            start = col + 1
    return problems


def part1(data: str):
    parsed = parse(data)
    return sum(sum(numbers) if op == "+" else prod(numbers) for numbers, op in parsed)


def part2(data: str):
    parsed = parse(data)
    return None

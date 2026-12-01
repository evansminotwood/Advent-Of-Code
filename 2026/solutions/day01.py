"""Advent of Code 2026 Day 1: https://adventofcode.com/2026/day/1"""
from collections import Counter
from math import prod


def parse(data: str):
    return [int(line) for line in data.splitlines()]


def part1(data: str):
    parsed = parse(data)
    return prod(n for n, _ in Counter(parsed).most_common(3))


def part2(data: str):
    parsed = parse(data)
    return prod(n for n, _ in Counter(parsed).most_common()[-3:])

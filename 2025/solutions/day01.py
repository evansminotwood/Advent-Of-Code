"""Advent of Code 2025 Day 1: https://adventofcode.com/2025/day/1"""


def parse(data: str):
    return [(line[0], int(line[1:])) for line in data.splitlines()]


def part1(data: str):
    parsed = parse(data)
    dial = 50
    hits = 0
    for direction, distance in parsed:
        if direction == "R":
            dial = (dial + distance) % 100
        else:
            dial = (dial - distance) % 100
        if dial == 0:
            hits += 1
    return hits


def part2(data: str):
    parsed = parse(data)
    dial = 50
    hits = 0
    for direction, distance in parsed:
        if direction == "R":
            # Every multiple of 100 reached on the way up is a pass over 0.
            hits += (dial + distance) // 100
            dial = (dial + distance) % 100
        else:
            # Mirror the dial so turning left counts the same way as turning right.
            hits += ((100 - dial) % 100 + distance) // 100
            dial = (dial - distance) % 100
    return hits

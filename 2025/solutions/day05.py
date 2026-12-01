"""Advent of Code 2025 Day 5: https://adventofcode.com/2025/day/5"""


def parse(data: str):
    ranges_block, ids_block = data.split("\n\n")
    ranges = [tuple(map(int, line.split("-"))) for line in ranges_block.splitlines()]
    ids = [int(line) for line in ids_block.splitlines()]
    return ranges, ids


def part1(data: str):
    ranges, ids = parse(data)
    return sum(any(start <= i <= end for start, end in ranges) for i in ids)


def part2(data: str):
    ranges, _ = parse(data)
    # Sort by start and merge overlapping ranges, so each fresh ID is counted once.
    total = 0
    current_start, current_end = None, None
    for start, end in sorted(ranges):
        if current_end is not None and start <= current_end:
            current_end = max(current_end, end)
        else:
            if current_end is not None:
                total += current_end - current_start + 1
            current_start, current_end = start, end
    total += current_end - current_start + 1
    return total

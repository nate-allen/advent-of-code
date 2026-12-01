#!/usr/bin/env python3
"""Advent of Code 2026 - Day 1: Dusty Shed"""

import math
from collections import Counter

from aoc import run


def parse(text: str) -> list[int]:
    """Parses the puzzle input data: one container ID per line."""
    return [int(line) for line in text.splitlines()]


def part_1(ids: list[int]) -> int:
    """Part 1: Multiply together the three IDs that appear most often."""
    most_common = Counter(ids).most_common(3)

    return math.prod(container_id for container_id, _ in most_common)


def part_2(ids: list[int]) -> int:
    """Part 2: Multiply together the three IDs that appear least often."""
    least_common = Counter(ids).most_common()[-3:]

    return math.prod(container_id for container_id, _ in least_common)


if __name__ == '__main__':
    # Expected answers, None until known.
    run(parse, part_1, part_2, expected={
        1: {'test': 186276, 'real': 164978112},
        2: {'test': 193050, 'real': 115458408},
    })

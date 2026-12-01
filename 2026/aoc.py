"""Shared runner for the Advent of Code day files in this folder.

A day file defines parse(), part_1() and part_2(), then calls:

    run(parse, part_1, part_2, expected={...})

On the command line:

    python3 day-01.py 1         # Part 1: the example, then the real input if the example passes
    python3 day-01.py 2 test    # Part 2: the example only
    python3 day-01.py 2 real    # Part 2: the real input only
    python3 day-01.py           # Prompts for the part and the input
"""

import argparse
import sys
import time
from collections.abc import Callable
from pathlib import Path

# Accepted spellings for which input to run.
MODES = {'t': 'test', 'test': 'test', 'r': 'real', 'real': 'real', 'b': 'both', 'both': 'both'}

# ANSI color codes, left out when the output isn't a terminal.
if sys.stdout.isatty():
    YELLOW, GREEN, RED, RESET = '\033[33m', '\033[32m', '\033[31m', '\033[0m'
else:
    YELLOW = GREEN = RED = RESET = ''


def run(parse: Callable, part_1: Callable, part_2: Callable, expected: dict) -> None:
    """Runs the chosen part of the calling day file and checks the answer.

    `expected` holds the known answers, with None for ones not known yet:
    {1: {'test': None, 'real': None}, 2: {'test': None, 'real': None}}
    """
    part, mode = read_choices()
    solve = part_1 if part == 1 else part_2
    kinds = ('test', 'real') if mode == 'both' else (mode,)

    for kind in kinds:
        if not run_input(part, kind, parse, solve, expected[part][kind]):
            if mode == 'both' and kind == 'test':
                print()
                print('The example failed, so the real input was not run.')
            break


def run_input(part: int, kind: str, parse: Callable, solve: Callable, expected) -> bool:
    """Runs one part against one input file and prints the result.

    Returns False only when the answer is known to be wrong.
    """
    # The data sits next to the day file: day-01.py reads data/day-01.txt and data/day-01-test.txt.
    day_file = Path(sys.modules['__main__'].__file__).resolve()
    suffix = '-test' if kind == 'test' else ''
    data_file = day_file.parent / 'data' / f'{day_file.stem}{suffix}.txt'

    print()
    print(f'{YELLOW}Part {part} ({kind}){RESET}')

    text = data_file.read_text().rstrip('\n') if data_file.exists() else ''
    if not text.strip():
        print(f'No data in data/{data_file.name}, skipping.')
        return True

    start = time.perf_counter()
    answer = solve(parse(text))
    end = time.perf_counter()

    if expected is None:
        verdict = f'{YELLOW}? no expected answer yet{RESET}'
    elif answer == expected:
        verdict = f'{GREEN}✓ correct{RESET}'
    else:
        verdict = f'{RED}✗ expected {expected}{RESET}'

    print(f'{YELLOW}Answer:   {RESET}{answer}  {verdict}')
    print(f'{YELLOW}Time:     {RESET}{round(end - start, 4)} seconds')

    return expected is None or answer == expected


def read_choices() -> tuple[int, str]:
    """Reads the part and input to run from the command line, prompting if no part was given."""
    parser = argparse.ArgumentParser(description=sys.modules['__main__'].__doc__)
    parser.add_argument(
        'part', nargs='?', type=int, choices=(1, 2), metavar='part',
        help='puzzle part to run (1 or 2); you are prompted if this is left out',
    )
    parser.add_argument(
        'mode', nargs='?', type=str.lower, choices=tuple(MODES), default='both', metavar='input',
        help='test (example only), real (real input only) or both (example first, '
             'then the real input if the example passes); defaults to both',
    )
    args = parser.parse_args()

    if args.part is not None:
        return args.part, MODES[args.mode]

    while True:
        part = input('Which part do you want to run? (1/2): ').strip()
        if part in ('1', '2'):
            break
        print('Invalid part. Please enter 1 or 2.')

    while True:
        mode = input('Which input? (test/real/both) [both]: ').strip().lower() or 'both'
        if mode in MODES:
            return int(part), MODES[mode]
        print('Invalid input. Please enter test, real or both.')

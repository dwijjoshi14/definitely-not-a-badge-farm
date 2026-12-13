#!/usr/bin/env python3
"""joke-cli: print one random bad joke from jokes.json.

No dependencies. Python 3.8 or newer.
"""

import argparse
import json
import random
from pathlib import Path

VERSION = "1.0.0"
JOKES_PATH = Path(__file__).with_name("jokes.json")


def load_jokes(path=JOKES_PATH):
    """Read the joke list from disk."""
    return json.loads(path.read_text(encoding="utf-8"))


def make_parser():
    parser = argparse.ArgumentParser(
        prog="joke-cli",
        description="Print a random bad joke. That is the whole program.",
    )
    parser.add_argument(
        "-n",
        "--number",
        type=int,
        default=1,
        help="how many jokes to print (default: 1)",
    )
    parser.add_argument(
        "-l",
        "--list",
        action="store_true",
        help="list every joke with its line number, then exit",
    )
    parser.add_argument(
        "-s",
        "--seed",
        type=int,
        help="seed the picker so the same seed gives the same joke",
    )
    parser.add_argument(
        "-v",
        "--version",
        action="version",
        version=f"%(prog)s {VERSION}",
        help="print the version and exit",
    )
    return parser


def main(argv=None):
    args = make_parser().parse_args(argv)

    jokes = load_jokes()

    if not jokes:
        print("No jokes in jokes.json. That is the joke.")
        return 1

    if args.list:
        for number, joke in enumerate(jokes, start=1):
            print(f"{number:>3}. {joke}")
        return 0

    picker = random.Random(args.seed)
    wanted = max(1, args.number)
    for _ in range(min(wanted, len(jokes))):
        print(picker.choice(jokes))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

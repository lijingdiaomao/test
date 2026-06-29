#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""Extract road names containing 渚路/竹路 patterns from tokenized text."""

from __future__ import print_function

import argparse
import re
import sys


# 渚 路 / 竹 路 | 渚路 / 竹路 (compound) | single token with 渚路/竹路
ROAD_PATTERN = re.compile(
    r"(?:(?P<prev>\S+)\s+(?P<sep>渚|竹)\s+(?P<road>路\S*))"
    r"|(?:(?P<compound>\S+[渚竹])\s+(?P<road2>路\S*))"
    r"|(?:(?P<prev2>\S+)\s+(?P<combined>\S*(?:渚路|竹路)\S*))"
    r"|(?:(?P<only>\S*(?:渚路|竹路)\S*))"
)


def extract_road_from_line(line):
    """Extract road name from one tokenized line, or return None."""
    match = ROAD_PATTERN.search(line.strip())
    if not match:
        return None

    if match.group("prev") is not None:
        return "{} {} {}".format(
            match.group("prev"), match.group("sep"), match.group("road")
        )
    if match.group("compound") is not None:
        return "{} {}".format(match.group("compound"), match.group("road2"))
    if match.group("prev2") is not None:
        return "{} {}".format(match.group("prev2"), match.group("combined"))
    return match.group("only")


def process_file(input_path, output_path):
    with open(input_path, "r", encoding="utf-8") as fin, open(
        output_path, "w", encoding="utf-8"
    ) as fout:
        for line in fin:
            road = extract_road_from_line(line)
            if road is not None:
                fout.write(road + "\n")


def main(argv=None):
    parser = argparse.ArgumentParser(
        description=(
            "Extract road names from tokenized text. "
            "Matches patterns: 渚 路, 竹 路, 渚路, 竹路."
        )
    )
    parser.add_argument("input", help="Input text file (one tokenized sentence per line)")
    parser.add_argument("output", help="Output text file")
    args = parser.parse_args(argv)

    try:
        process_file(args.input, args.output)
    except IOError as exc:
        print("Error: {}".format(exc), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

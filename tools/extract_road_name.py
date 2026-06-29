#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""Extract road names containing 渚路/竹路 patterns from tokenized text."""

from __future__ import print_function

import argparse
import sys


def _has_road_suffix(token):
    return token == "路" or token.startswith("路")


def extract_road_from_line(line):
    """Extract road name from one tokenized line, or return None."""
    tokens = line.strip().split()
    if not tokens:
        return None

    for i, token in enumerate(tokens):
        if i + 1 >= len(tokens):
            continue
        next_token = tokens[i + 1]
        if not _has_road_suffix(next_token):
            continue

        # "渚 路" / "竹 路": standalone 渚 or 竹 followed by 路*
        if token == "渚" or token == "竹":
            if i == 0:
                continue
            start_idx = i - 1
            end_idx = i + 1
            return " ".join(tokens[start_idx:end_idx + 1])

        # "渚路" / "竹路": compound token ending with 渚/竹 followed by 路*
        if token.endswith("渚") and token != "渚":
            start_idx = i
            end_idx = i + 1
            return " ".join(tokens[start_idx:end_idx + 1])

        if token.endswith("竹") and token != "竹":
            start_idx = i
            end_idx = i + 1
            return " ".join(tokens[start_idx:end_idx + 1])

        # Single token containing 渚路 or 竹路
        if "渚路" in token or "竹路" in token:
            if i == 0:
                return token
            return " ".join([tokens[i - 1], token])

    return None


def process_file(input_path, output_path):
    with open(input_path, "r", encoding="utf-8") as fin:
        lines = fin.readlines()

    results = []
    for line in lines:
        road = extract_road_from_line(line)
        if road is not None:
            results.append(road)

    with open(output_path, "w", encoding="utf-8") as fout:
        for road in results:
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

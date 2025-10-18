#!/usr/bin/env python3
"""lyrics_blanker.py

Simple CLI to blank random words from input text preserving line breaks.

Usage examples:
    python lyrics_blanker.py --input-file song.txt --percent 20 --exclude-file exclude.txt

"""

import argparse
import random
import re
import sys
from typing import Set, List

BLANK = "________"
WORD_RE = re.compile(r"\w+|[^\w\s]+|\s+")


def load_excluded(filepath: str) -> Set[str]:
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            words = {line.strip() for line in f if line.strip()}
            return {w.lower() for w in words}
    except FileNotFoundError:
        print(f"Excluded file '{filepath}' not found. Continuing without exclusions.")
        return set()


def choose_blank_indices(tokens: List[str], percent: float, excluded: Set[str]) -> Set[int]:
    word_indices = [i for i, t in enumerate(tokens) if t.strip() and t.isalnum()]
    # filter out excluded words
    word_indices = [i for i in word_indices if tokens[i].lower() not in excluded]
    if not word_indices:
        return set()
    count = int(round(len(word_indices) * (percent / 100.0)))
    if count <= 0:
        return set()
    return set(random.sample(word_indices, min(count, len(word_indices))))


def blank_text(text: str, percent: float, excluded: Set[str]) -> str:
    lines = text.splitlines(keepends=True)
    out_lines = []
    for line in lines:
        tokens = WORD_RE.findall(line)
        blank_idxs = choose_blank_indices(tokens, percent, excluded)
        for i in blank_idxs:
            tokens[i] = BLANK
        out_lines.append("".join(tokens))
    return "".join(out_lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Blank random words in text to make lyric worksheets.")
    parser.add_argument("--input-file", "-i", required=False, help="Input text file. If omitted reads stdin.")
    parser.add_argument("--percent", "-p", type=float, default=20.0, help="Percentage of words to blank (0-100).")
    parser.add_argument("--exclude-file", "-e", help="File with words (one per line) to exclude from blanking.")
    args = parser.parse_args(argv)

    if args.percent < 0 or args.percent > 100:
        print("Percent must be between 0 and 100.")
        sys.exit(2)

    excluded = set()
    if args.exclude_file:
        excluded = load_excluded(args.exclude_file)

    if args.input_file:
        with open(args.input_file, "r", encoding="utf-8") as f:
            text = f.read()
    else:
        text = sys.stdin.read()

    out = blank_text(text, args.percent, excluded)
    print(out)


if __name__ == "__main__":
    main()

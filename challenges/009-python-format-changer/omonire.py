#!/usr/bin/env python3
"""
Challenge 009 - Python Input Format Changer (advanced edition)
==============================================================
Author : @omonire
Track  : 2 (Python) | Level: Any

Challenge requirements (all covered):
  * Ask the user for input using input()
  * Change the format in at least one way
  * Print the original AND the new formatted version
  * Keep the code clean and readable

Going advanced:
  * 14 transforms: case, slug, snake, kebab, camel, pascal, const,
    reverse, rot13, truncate, squeeze ...
  * Colourised + column-aligned output (auto-off when piped / NO_COLOR)
  * Live statistics: counts, longest word, palindrome check
  * ASCII frequency histogram of the most used characters
  * One-shot mode:  python omonire.py "Dev Tempo Dot"

Run:
  python omonire.py
  python omonire.py "Dev Tempo Dot"
"""

from __future__ import annotations

import argparse
import os
import re
import sys
import unicodedata
from collections import Counter
from typing import Callable

DEFAULT_SAMPLE = "Dev Tempo Dot makes you faster"

# Windows terminals default to cp1252, which cannot encode box-drawing
# characters (─, █, ✓). Force UTF-8 so output works everywhere.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

# ----------------------------------------------------------------- colour

USE_COLOR = sys.stdout.isatty() and "NO_COLOR" not in os.environ


def paint(text: str, *codes: int) -> str:
    """Wrap text in ANSI colours when the terminal supports them."""
    if not USE_COLOR:
        return text
    return "\033[" + ";".join(map(str, codes)) + "m" + text + "\033[0m"


def bold(text: str) -> str:
    return paint(text, 1)


def dim(text: str) -> str:
    return paint(text, 2)


def cyan(text: str) -> str:
    return paint(text, 36)


def green(text: str) -> str:
    return paint(text, 32)


# ------------------------------------------------------------- transforms

def _words(text: str) -> list[str]:
    """Split on anything that is not a letter or digit."""
    return [w for w in re.split(r"[^0-9A-Za-z]+", text) if w]


def to_slug(text: str) -> str:
    ascii_text = (
        unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    )
    return "-".join(_words(ascii_text.lower()))


def to_snake(text: str) -> str:
    return "_".join(w.lower() for w in _words(text))


def to_kebab(text: str) -> str:
    return "-".join(w.lower() for w in _words(text))


def to_camel(text: str) -> str:
    words = _words(text)
    if not words:
        return ""
    first, *rest = words
    return first.lower() + "".join(w.capitalize() for w in rest)


def to_pascal(text: str) -> str:
    return "".join(w.capitalize() for w in _words(text))


def to_const(text: str) -> str:
    return "_".join(w.upper() for w in _words(text))


def to_reverse(text: str) -> str:
    return text[::-1]


def to_no_spaces(text: str) -> str:
    return re.sub(r"\s+", "", text)


def to_squeeze(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def to_rot13(text: str) -> str:
    table = str.maketrans(
        "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ",
        "nopqrstuvwxyzabcdefghijklmNOPQRSTUVWXYZABCDEFGHIJKLM",
    )
    return text.translate(table)


def to_truncate(text: str, limit: int = 28) -> str:
    return text if len(text) <= limit else text[: limit - 1].rstrip() + "\u2026"


TRANSFORMS: list[tuple[str, Callable[[str], str]]] = [
    ("UPPERCASE", str.upper),
    ("lowercase", str.lower),
    ("Title Case", str.title),
    ("Reversed", to_reverse),
    ("No Spaces", to_no_spaces),
    ("Squeezed", to_squeeze),
    ("Slug", to_slug),
    ("snake_case", to_snake),
    ("kebab-case", to_kebab),
    ("camelCase", to_camel),
    ("PascalCase", to_pascal),
    ("CONST_CASE", to_const),
    ("rot13", to_rot13),
    ("Truncated(28)", to_truncate),
]


# ----------------------------------------------------------------- stats

def show_stats(text: str) -> None:
    """Print counts, a palindrome check and a character histogram."""
    counts = Counter(ch for ch in text if not ch.isspace())
    letters = [ch for ch in text if ch.isalpha()]
    words = text.split()
    longest = max(words, key=len) if words else "-"

    core = re.sub(r"[^0-9a-z]", "", text.lower())
    palindrome = bool(core) and core == core[::-1]

    print(dim("\n  " + "\u2500" * 44))
    print(dim("  STATS"))
    print(dim("  " + "\u2500" * 44))
    rows = [
        ("Characters", str(len(text))),
        ("Letters", str(len(letters))),
        ("Words", str(len(words))),
        ("Longest word", f"{longest} ({len(longest)})"),
        ("Unique chars", str(len(counts))),
        ("Palindrome", "yes" if palindrome else "no"),
    ]
    for key, value in rows:
        print(f"  {dim(key.ljust(16))} {value}")

    if counts:
        print(dim("\n  TOP CHARACTERS"))
        peak = counts.most_common(1)[0][1]
        for ch, n in counts.most_common(6):
            bar_len = max(1, round(n / peak * 20))
            shown = ch if ch.isprintable() and not ch.isspace() else "?"
            print(f"    {shown}  {green('\u2588' * bar_len)} {n}")


# ------------------------------------------------------------------ main

def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Challenge 009 - Python Input Format Changer (@omonire)"
    )
    parser.add_argument(
        "text",
        nargs="?",
        help="text to format (skips the interactive input() prompt)",
    )
    parser.add_argument(
        "--no-color",
        action="store_true",
        help="disable ANSI colours",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    global USE_COLOR
    args = parse_args(sys.argv[1:] if argv is None else argv)
    if args.no_color:
        USE_COLOR = False

    print(bold("\n  CHALLENGE 009 \u00b7 PYTHON INPUT FORMAT CHANGER"))
    print(dim("  author: @omonire\n"))

    if args.text is not None:
        original = args.text
    else:
        original = input(cyan("  Enter some text: "))

    if not original:
        original = DEFAULT_SAMPLE
        print(dim("  (empty input - using a default sample instead)"))

    print(f"\n  {dim('Original:')} {bold(original)}\n")

    label_width = 16
    for label, fn in TRANSFORMS:
        print(f"  {cyan(label.ljust(label_width))} {fn(original)}")

    show_stats(original)
    print(green("\n  \u2713 done - same input, fourteen new looks.\n"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

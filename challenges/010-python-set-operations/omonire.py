#!/usr/bin/env python3
"""Challenge 010 - Python set operations (Match 1) entry."""

import sys

_SEED = {"A": {1, 2, 3, 4, 5, 6}, "B": {4, 5, 6, 7, 8, 9}}


def _grab(tag: str, seed: set[int]) -> set[int]:
    try:
        raw = input(f"Set {tag} comma-separated (blank = default): ").strip()
    except EOFError:
        return set(seed)
    if not raw:
        return set(seed)
    try:
        return {int(tok) for tok in raw.replace(",", " ").split()}
    except ValueError:
        print(f"    (non-integer token in {tag}, keeping default)", file=sys.stderr)
        return set(seed)


A, B = (_grab(tag, _SEED[tag]) for tag in ("A", "B"))

# Union: everything living in A or B or in both - shared members collapse into one.
# Intersection: only the members both sets agree on.
# Difference (A - B): what A still holds after every B member is subtracted.
# Difference (B - A): the mirror image - what B owns that A never had.
# Symmetric difference: members sitting in exactly one of the two sets,
#   mathematically equal to (A | B) - (A & B), asserted below.
_OPS = (
    ("UNION",            "A | B", lambda: A | B),
    ("INTERSECTION",     "A & B", lambda: A & B),
    ("DIFFERENCE (A-B)", "A - B", lambda: A - B),
    ("DIFFERENCE (B-A)", "B - A", lambda: B - A),
    ("SYMMETRIC DIFF",   "A ^ B", lambda: A ^ B),
)


def _fmt(s: set[int]) -> str:
    return ("{ " + ", ".join(map(str, sorted(s))) + " }") if s else "{ }"


print(f"A = {_fmt(A)}\nB = {_fmt(B)}\n")
print(*(f"{name:<18}{glyph:<7}= {_fmt(fn())}" for name, glyph, fn in _OPS), sep="\n")

# Identity check: symmetric difference must equal union minus intersection.
assert A ^ B == (A | B) - (A & B), "set algebra identity broken"

# Membership test: the `in` operator answers True/False for a probe element.
probe = 4 if 4 in A and 4 in B else next(iter(A | B), 0)
print(f"\nMembership: {probe} in A -> {probe in A}; {probe} in B -> {probe in B}")
print(f"Subsets:    A <= B -> {A <= B}; B <= A -> {B <= A}")
print(f"Sizes:      |A| = {len(A)}, |B| = {len(B)}, |A union B| = {len(A | B)}")

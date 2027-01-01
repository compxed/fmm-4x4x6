"""Verify trace certificates for the three equal-count changes using only JSON files."""
import csv
from fractions import Fraction
import gzip
import json
from math import lcm
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]

# One-based term indices. The old grid has D = 24 but the orbit permits D = 12.
GRID = [(52, 77, "153/256"), (34, 66, "529/324")]
CERTIFICATES = {
    "4x4x16": ((12, GRID), (12, GRID)),
    "4x7x15": ((6, [(1, 76, "1/4"), (25, 170, "10/9")]), (2, [(1, 132, "1/4")])),
    "4x7x16": ((6, [(1, 76, "1/4"), (25, 164, "-1/36")]), (2, [(1, 135, "1/4")])),
}


def check(path, bound, witnesses):
    with gzip.open(ROOT / path, "rt") as f:
        data = json.load(f)
    a, b, c = data["n"]
    U, V, W = [[[Fraction(x) for x in row] for row in data[name]] for name in "uvw"]
    denominator = lcm(*(x.denominator for mat in (U, V, W) for row in mat for x in row))

    def trace(i, j):
        u, v, w = U[i-1], V[j-1], W[j-1]
        return sum(u[r*b+s] * v[s*c+t] * w[t*a+r]
                   for r in range(a) for s in range(b) for t in range(c))

    required = 1
    for i, j, expected in witnesses:
        value = trace(i, j) * trace(j, i)
        if value != Fraction(expected):
            raise ValueError(f"{path} terms {i},{j} yield {value}")
        required = lcm(required, value.denominator)
    # D^6 must be divisible by every witness denominator. Test every smaller D.
    if denominator % bound or next(d for d in range(1, denominator+1) if d**6 % required == 0) != bound:
        raise ValueError(f"{path} has an incomplete certificate")
    return denominator


if __name__ == "__main__":
    with (HERE / "recipes.csv").open() as f:
        previous = {r["format"]: r["previous"] for r in csv.DictReader(f)}
    with (HERE / "results.csv").open() as f:
        current = {r["format"]: r["json"] for r in csv.DictReader(f)}
    for key, (before, after) in CERTIFICATES.items():
        previous_d = check(previous[key], *before)
        current_d = check(current[key], *after)
        if current_d != after[0]:
            raise ValueError(f"{key} does not attain the new bound")
        print(key, previous_d, "->", current_d, "orbit bounds", before[0], after[0])

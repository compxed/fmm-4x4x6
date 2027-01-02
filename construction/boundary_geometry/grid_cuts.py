"""Verify the frame geometry and scan every flat spanned by a subset of its nodes."""

import csv
import subprocess
import sys
from collections import Counter
from pathlib import Path

import boundary
import proof
from directions import encode, inputs, red
from rebuild import ROOT, fetch


def points():
    raw = (ROOT / "directions.txt").read_text().split("4 3 9 dist")[0].splitlines()[1:]
    P = [
        tuple("0+-".index(s) if s != "-" else -1 for s in line.split()[0])
        for line in raw
        if line.split()[1] == "6"
    ]
    G = [[0, 1, 9, 14], [3, 2, 5, 12], [4, 10, 6, 11], [7, 8, 13, 15]]
    signs = [[1, -1, -1, -1], [-1, 1, -1, 1], [-1, -1, 1, -1], [-1, 1, 1, 1]]
    assert len(set(P)) == 16
    grid = [[tuple(s * x for x in P[j]) for j, s in zip(row, sg)] for row, sg in zip(G, signs)]
    for line in grid + list(zip(*grid)):
        assert all(sum(x) == 0 for x in zip(*line))
    basis = [dict(enumerate(pt)) for row in grid[:3] for pt in row[:3]]
    assert not boundary.kernel([proof.nz(v) for v in basis])
    # Match the 16 points with the directions carried by three rank-one outputs.
    observed = Counter()
    for X, Y, W in fetch((3, 4, 9)):
        factors = proof.factor(W)
        if len(factors) == 1:
            z = factors[0][1]
            observed[tuple(z.get(j, 0) for j in range(9))] += 1
    assert {q for q, n in observed.items() if n == 3} == set(P)
    return P


def intersect(B, pt):
    vals = [sum(x * y for x, y in zip(row, pt)) for row in B]
    if not any(vals):
        return B
    j = max(i for i, v in enumerate(vals) if v)
    # Rightmost nonzero evaluation keeps the earlier leading ones in RREF.
    return tuple(
        tuple(x - proof.div(v, vals[j]) * y for x, y in zip(r, B[j])) if v else r
        for i, (r, v) in enumerate(zip(B, vals))
        if i != j
    )


def exact_rank(H, B):
    cols = []
    for i in range(80):
        row = {}
        for j, form in enumerate(B):
            x = {}
            for k, v in enumerate(form):
                if v:
                    boundary.add(x, v, H[k][i])
            row.update({(j, k): z for k, z in x.items()})
        cols.append(row)
    return 80 - len(boundary.kernel(cols))


def run(exe):
    P = points()
    flats = {tuple(tuple(int(i == j) for j in range(9)) for i in range(9)): ()}
    for j, point in enumerate(P):
        for B, indices in list(flats.items()):
            if B:
                flats.setdefault(intersect(B, point), indices + (j,))
    H = inputs(3, 4)
    q = (
        "\n".join(" ".join([str(len(B))] + [str(red(x)) for row in B for x in row]) for B in flats)
        + "\n"
    ).encode()
    output = subprocess.check_output([exe, "cuts"], input=encode(H, 3, 4) + q)
    ranks = list(map(int, output.split()))
    assert len(ranks) == len(flats)
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["width", "flats", "minimum_pairs", "mod5_minimizers", "witness_point_ids"])
    for dim in range(1, 9):
        choices = [(v, B) for B, v in zip(flats, ranks) if len(B) == dim]
        lowest, B = min(choices)
        assert exact_rank(H, B) == lowest
        writer.writerow(
            [
                dim,
                len(choices),
                lowest,
                sum(v == lowest for v, _ in choices),
                " ".join(map(str, flats[B])),
            ]
        )


if __name__ == "__main__":
    run(Path(sys.argv[1]).resolve())

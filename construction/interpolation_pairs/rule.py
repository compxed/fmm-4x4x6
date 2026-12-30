"""Verify the seventh shared direction in the 3 by 3 by 2 orientation."""
from fractions import Fraction
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from construction.interpolation_pairs.rebuild import ROOT, blocks, grid, interpolated
from construction.six_pairs.rebuild import exact


def rank(rows):
    pivots = {}
    for row in rows:
        a = list(map(Fraction, row))
        for i, b in sorted(pivots.items()):
            v = a[i]
            if v:
                a = [x - v*y for x, y in zip(a, b)]
        if any(a):
            k = next(i for i, x in enumerate(a) if x)
            pivots[k] = [x / a[k] for x in a]
    return len(pivots)


def on_line(matrix, vector):
    """Test whether all columns belong to the specified one-dimensional space."""
    k = next(i for i, x in enumerate(vector) if x)
    return all(matrix.get((i, j), 0) * vector[k] == matrix.get((k, j), 0) * vector[i]
               for j in {b for _, b in matrix} for i in range(len(vector)))


def outside(row):
    """Contract each of the two row indices against its plane normal."""
    h, g = (-2, -2, 1), (1, 2, 2)
    return ([sum(h[a] * row[a, i, b, j] for a in range(3))
             for i, b, j in product(range(2), range(3), range(2))]
            + [sum(g[b] * row[a, i, b, j] for b in range(3))
               for a, i, j in product(range(3), range(2), range(2))])


def verify_rule():
    block = blocks.reorder(interpolated((1, 1, 2)), (1, 2, 0))
    assert exact((3, 3, 2), block)[0] == 324
    ix = list(product(range(3), range(2), range(3), range(2)))
    c = [{(a, i, b, j): v.get((a, i), 0) * w.get((b, j), 0) for a, i, b, j in ix}
         for _, v, w in block]
    assert rank([row.values() for row in c]) == 15
    residuals = [outside(row) for row in c]
    assert rank(residuals) == 8
    assert [i for i, v in enumerate(residuals) if not any(v)] == [0, 1, 3, 4, 6, 7]
    left = ((1, 0), (0, 1), (2, 2))
    right = ((-2, 2), (1, 0), (0, -1))
    combination = {p: 2*c[12][p] - 2*c[13][p] + c[14][p] for p in ix}
    assert combination == {(a, i, b, j): left[a][i] * right[b][j] for a, i, b, j in ix}
    assert not any(outside(combination))
    dims, tail = grid.unjson(ROOT / "construction/pair_reductions/inner/4x4x4_m48_Q.json.gz")
    assert dims == (4, 4, 4) and len(tail) == 48 and exact(dims, tail)[0] == 4096
    hits = [i for i, (_, v, w) in enumerate(tail)
            if on_line(v, (0, 0, 1, 1)) and on_line(w, (0, 0, 1, -1))]
    assert hits == [0, 20, 25, 41]
    return 2 * len(block) * len(tail) - 7 * len(hits)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    print(f"Two aligned blocks use {verify_rule()} products.")

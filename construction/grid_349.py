"""Construct the 80-product scheme for <3,4,9> over Q.

The 72 fixed U,W pairs use monomial coordinates. The other eight pairs
are exact rational input data. Solve all 36 right-hand sides together.
See GRID.md for the construction and coefficient conventions.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations, product
from math import prod

from build import Scheme, export
from interpolation import rref

Z = (0, 1, -1, 2)
LABELS = range(4)


def add(x, y, scale=1):
    return tuple(a + scale*b for a, b in zip(x, y, strict=True))


def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def edge(i, j):
    i, j = sorted((i, j))
    return tuple(int(k == i) - int(k == j) for k in range(3))


def point(i, j, k):
    i, j, k = sorted((i, j, k))
    return add(edge(i, j), edge(i, k))


def dual(frame):
    # The rows of the inverse of the column frame are its dual.
    rows = [list(row) + [int(i == j) for j in range(3)]
            for i, row in enumerate(zip(*frame))]
    reduced, _ = rref(rows, 3)
    return [row[3:] for row in reduced]


def p(x):
    return 1, x


def q(x):
    return 1, x, x*x


def form(f, i, j, basis):
    return tuple(a*b*c for a, b, c in product(f, basis(Z[i]), basis(Z[j])))


def denominator(i):
    return prod(Z[i]-z for j, z in enumerate(Z) if i != j)


def nodes():
    for i, j in product(LABELS, repeat=2):
        if i == j:
            frame = [edge(i, k) for k in LABELS if k != i]
        else:
            frame = [edge(i, j)] + [point(i, j, k) for k in LABELS if k not in (i, j)]
        for f, g in zip(frame, dual(frame)):
            yield form(f, i, j, p), form(g, i, j, q)


def blocks():
    """Twelve blocks for each of the two axes of the interpolation grid."""
    for reverse in (False, True):
        for i in LABELS:
            others = [j for j in LABELS if j != i]
            f = {j: edge(i, j) for j in others}
            g = dict(zip(others, dual(list(f.values()))))
            for j, k in combinations(others, 2):
                m = next(h for h in others if h not in (j, k))
                t = point(i, j, k)
                mu = dot(g[j], t) / dot(g[k], t)
                alpha = F(1, (Z[k]-Z[j])*(Z[k]-Z[m]))
                beta = -mu * (Z[i]-Z[k]) / denominator(j)
                ratio = F(1, (Z[j]-Z[k])*(Z[j]-Z[m])) / beta

                def fixed(a, b, basis):
                    return form(a, b, i, basis) if reverse else form(a, i, b, basis)

                u = add(fixed(f[j], j, p), fixed(f[k], k, p), ratio)
                w = add((alpha*x for x in fixed(g[j], k, q)), fixed(g[k], j, q), beta)
                yield u, w


def solve(rows, width):
    """Sparse solve also used by node_grid.py for the larger grids."""
    pivots = {}
    for row in rows:
        while row:
            j = min(row)
            if j == width:
                raise ValueError("inconsistent coefficient equations")
            x = row.pop(j)
            if j not in pivots:
                pivots[j] = {k: F(y, x) for k, y in row.items()}
                break
            for k, y in pivots[j].items():
                row[k] = row.get(k, 0) - x*y
                if not row[k]:
                    del row[k]
    if len(pivots) != width:
        raise ValueError(f"expected {width} pivots, got {len(pivots)}")
    values = [0]*width
    for j in reversed(range(width)):
        row = pivots[j]
        values[j] = row.get(width, 0) - sum(y*values[k] for k, y in row.items() if k != width)
    return values


def mixed():
    path = Path(__file__).with_name("mixed_349.txt")
    for line in path.read_text().splitlines():
        fields = tuple(map(F, line.split()))
        if len(fields) != 39:
            raise ValueError("expected 12 U and 27 W coefficients")
        yield fields[:12], fields[12:]


def grid():
    groups = list(nodes()), list(blocks()), list(mixed())
    if tuple(map(len, groups)) != (48, 24, 8):
        raise ValueError("wrong number of grid terms")
    pairs = sum(groups, [])
    # For A[i,j] and output C[h,l], the desired row is B[j,l] if i=h.
    # Reduce [U tensor W | target] over Q, using only the 80 product columns.
    rows = []
    for x, z in product(range(12), range(27)):
        i, j = divmod(x, 4)
        h, l = divmod(z, 9)
        rhs = [0]*36
        if i == h:
            rhs[9*j+l] = 1
        rows.append([F(u[x]*w[z]) for u, w in pairs] + list(map(F, rhs)))
    for t in range(80):
        pivot = next((r for r in range(t, len(rows)) if rows[r][t]), None)
        if pivot is None:
            raise ValueError("dependent U tensor W columns")
        rows[pivot], rows[t] = rows[t], rows[pivot]
        scale = rows[t][t]
        rows[t] = [v/scale for v in rows[t]]
        for r, row in enumerate(rows):
            if r != t and row[t]:
                rows[r] = [v-row[t]*p for v, p in zip(row, rows[t])]
    if any(any(row) for row in rows[80:]):
        raise ValueError("inconsistent product equations")
    return Scheme(3, 4, 9, [(u, tuple(rows[i][80:]), w)
                             for i, (u, w) in enumerate(pairs)])


if __name__ == "__main__":
    export(grid(), None)
    print("Reproduced 3x4x9 with 80 products in TXT, MMC JSON and Maple.")

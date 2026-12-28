"""Reconstruct the 82 products for 3x4 by 4x9 over Q, using only Python.

All vectors below are in the published coordinates. The two block corrections
per term and the mixed output weights are obtained by exact elimination.
See GRID.md for the frames, normalizations and coefficient equations.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod

from build import Scheme, export
from interpolation import primitive, rref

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
    return 1-x, x


def q(x):
    return 1-x*x, (x*x+x)//2, (x*x-x)//2


def form(f, i, j, basis):
    return tuple(a*b*c for a, b, c in product(f, basis(Z[i]), basis(Z[j])))


def sample(fn):
    return tuple(fn(s, t) for s, t in product(Z[:2], Z[:3]))


def denominator(i):
    return prod(Z[i]-z for j, z in enumerate(Z) if i != j)


def lift(i, k):
    a, b = [Z[h] for h in LABELS if h not in (i, k)]
    return sample(lambda s, t: F((s-Z[k])*(t-a)*(t-b), denominator(i)))


def middle(x, y):
    """Row-major 4x9 Kronecker product of two 2x3 forms."""
    return tuple(x[3*i+a]*y[3*j+b] for i, j, a, b in
                 product(range(2), range(2), range(3), range(3)))


def nodes():
    for i, j in product(LABELS, repeat=2):
        if i == j:
            frame = [(edge(i, k), k, k) for k in LABELS if k != i]
        else:
            frame = [(edge(i, j), j, i)]
            frame += [(point(i, j, k), k, k) for k in LABELS if k not in (i, j)]
        for (f, k, h), g in zip(frame, dual([x[0] for x in frame])):
            yield form(f, i, j, p), middle(lift(i, k), lift(j, h)), form(g, i, j, q)


THETA = (sample(lambda s, t: t-s), sample(lambda s, t: t*(t-s)))


def blocks():
    """Each V has the form v + x*dx + y*dy with x,y initially unknown."""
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
                h = sample(lambda s, t: (t-s)*(t-Z[m]))

                def fixed(a, b, basis):
                    return form(a, b, i, basis) if reverse else form(a, i, b, basis)

                def combine(x):
                    return middle(h, x) if reverse else middle(x, h)

                u = add(fixed(f[j], j, p), fixed(f[k], k, p), ratio)
                w = add((alpha*x for x in fixed(g[j], k, q)), fixed(g[k], j, q), beta)
                yield u, combine(lift(i, (i+1) % 4)), w, combine(THETA[0]), combine(THETA[1])


def mixed_inputs():
    """Two crossed terms and eight squares. W will be solved for below."""
    a, b = THETA
    yield (6, 0, 0, 0, 0, 3, -3, -6, -8, 1, 7, -2), middle(a, b)
    yield (6, 0, 0, 0, 0, -3, 3, -6, -8, 7, 1, -2), middle(b, a)
    e0, e1, e2 = (1, 0, 0), (0, 1, 0), (0, 0, 1)
    for h, vectors in ((b, (e1, e2)), (add(a, b), (e0, e1)),
                       (add(a, b, -1), (e0, e2)), (a, ((1, -2, 0), (3, 0, -2)))):
        for f in vectors:
            yield tuple(x*y for x in f for y in (0, 1, -1, 0)), middle(h, h)


def solve(rows, width):
    """Sparse elimination with the right-hand side in column width."""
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


def complete(first, second, last):
    # The mixed W matrices are skew on the two 3-dimensional column axes.
    skew = [(9*i+3*j+k, 9*i+3*k+j) for i in range(3) for j, k in combinations(range(3), 2)]
    width = 2*len(second) + len(skew)*len(last)
    rows = [[{} for _ in range(27)] for _ in range(12*36)]
    for i, j, k in product(range(3), range(4), range(9)):
        rows[(4*i+j)*36+9*j+k][9*i+k][width] = 1

    def accumulate(u, v, w, col):
        nz = [(k, z) for k, z in enumerate(w) if z]
        for i, x in enumerate(u):
            if not x:
                continue
            for j, y in enumerate(v):
                if not y:
                    continue
                xy = x*y
                for k, z in nz:
                    row = rows[36*i+j][k]
                    row[col] = row.get(col, 0) + xy*z
                    if not row[col]:
                        del row[col]

    for u, v, w in first + [b[:3] for b in second]:
        accumulate(u, v, (-z for z in w), width)
    for i, (u, _, w, dx, dy) in enumerate(second):
        accumulate(u, dx, w, 2*i)
        accumulate(u, dy, w, 2*i+1)
    col = 2*len(second)
    for u, v in last:
        for i, j in skew:
            basis = [0]*27
            basis[i], basis[j] = 1, -1
            accumulate(u, v, basis, col)
            col += 1

    solution = iter(solve((row for group in rows for row in group), width))
    yield from first
    for u, v, w, dx, dy in second:
        yield u, add(add(v, dx, next(solution)), dy, next(solution)), w
    for u, v in last:
        w = [0]*27
        for i, j in skew:
            w[i] = next(solution)
            w[j] = -w[i]
        yield u, v, tuple(w)


def grid():
    groups = list(nodes()), list(blocks()), list(mixed_inputs())
    if tuple(map(len, groups)) != (48, 24, 10):
        raise ValueError("unexpected grid product counts")
    terms = []
    for u, v, w in complete(*groups):
        u, a = primitive(u)
        v, b = primitive(v)
        terms.append((tuple(map(int, u)), tuple(map(int, v)), tuple(z/(a*b) for z in w)))
    return Scheme(3, 4, 9, terms)


if __name__ == "__main__":
    export(grid(), None)
    print("Reproduced 3x4x9 with 82 products in TXT, MMC JSON and Maple.")

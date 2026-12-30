"""Reconstruct the shared and direct 7x11x12 schemes from five small inputs."""
import csv
from fractions import Fraction as F
import hashlib
import itertools
import json
import math
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[1]
sys.path.insert(0, str(REPO))
from construction.grid_variants.rebuild import Q, sparse, strassen, unjson
from construction.six_pairs.sumy import coefficients
import verify


def exact(dims, terms):
    """Check a sparse intermediate tensor with row-major output coordinates."""
    m, k, n = dims
    scales = [math.lcm(*(v.denominator for t in terms for v in t[h].values()))
              for h in range(3)]
    rows = [[[(i * width + j, v) for (i, j), v in side.items()]
             for side, width in zip(term, (k, n, n))] for term in terms]
    return verify.exact(rows, scales, m, k, n, False), math.lcm(*scales)


TARGET = (7, 11, 12)
AX = ((0, 1), (1, 2), (0, 2))
INC = (((2, 0), (0, 0)), ((0, 1), (1, 0)), ((1, 1), (2, 1)))
HALVES = (4, 5, 6)


def accum(d, i, x):
    val = Q(d.get(i, 0) + x)
    if val:
        d[i] = val
    else:
        d.pop(i, None)


def add(a, b, c):
    for p, x in b.items():
        accum(a, p, c * x)


def expand(p):
    """Expand a scheme stored as common additions followed by output sums."""
    data = json.loads(p.read_bytes())
    m, k, n = data['n']
    r = data['m']
    u, v, w = ([], [], [])
    for h, l, rows in zip('uvw', (m * k, k * n, r), (u, v, w)):
        t = [{i: 1} for i in range(l)]

        def fold(y):
            z = {}
            for q in y:
                add(z, t[q['index']], q['value'])
            return z
        for y in data[h + '_fresh']:
            t.append(fold(y))
        for y in data[h]:
            rows.append(fold(y))
    return [({divmod(j, k): x for j, x in a.items()},
             {divmod(j, n): x for j, x in b.items()},
             {(j % m, j // m): v0[i] for j, v0 in enumerate(w) if i in v0})
            for i, (a, b) in enumerate(zip(u, v))]


def subblocks(files):

    def get(f):
        return unjson(files[f])[1]
    t = get('3x3x6_m40_Q.json.gz')
    # Apply a diagonal basis change and redistribute each term’s scalar factors.
    for a, b, w in t:
        for i, j in a:
            a[i, j] = Q(a[i, j] * F(1, 2))
        for i, j in b:
            b[i, j] = Q(b[i, j] * (F(1, 2) if j in (0, 4) else 4))
        for i, j in w:
            w[i, j] = Q(w[i, j] * (4 if j in (0, 4) else F(1, 2)))
    assert exact((3, 3, 6), t) == (2916, 2)
    assert set((abs(v) for s in t for z in s for v in z.values())) == {F(1, 2)}
    b = expand(files['low68.json'])
    c = get('grouped_4x5x6_m90_ZT.json.gz')
    d = expand(files['low105.json'])
    for dims, r, terms in [((3, 5, 6), 68, b), ((4, 5, 6), 90, c), ((4, 6, 6), 105, d)]:
        assert len(terms) == r and exact(dims, terms) == (math.prod(dims) ** 2, 1)
    return (t, b, c, d)


def move(t, h, offset=0, perm=None):

    def index(j, k):
        if j != h:
            return k
        return perm[k] if perm is not None else offset + k
    return [tuple(({(index(u, i), index(v, j)): x for (i, j), x in r.items()} for (u, v), r in zip(AX, s))) for s in t]


def swap(t, h, i, j, n):
    p = list(range(n))
    p[i], p[j] = (p[j], p[i])
    return move(t, h, perm=p)


def matrix(t, h, X, Y):
    """Change basis on one axis. The other incident factor uses the dual basis."""
    n = len(X)
    assert len(Y) == n and all((len(r) == n for r in X + Y))
    assert all((sum((x * y for x, y in zip(a, b))) == int(i == j) for i, a in enumerate(X) for j, b in enumerate(Y)))
    out = [list(s) for s in t]
    for (side, l), M in zip(INC[h], (X, Y)):
        for term in out:
            new = {}
            for p, x in term[side].items():
                for j, row in enumerate(M):
                    if row[p[l]]:
                        accum(new, (p[0], j) if l else (j, p[1]), x * row[p[l]])
            term[side] = new
    return list(map(tuple, out))


def embed(t, FAC):
    """Embed one outer product with zero padding on the shorter sides."""
    z = []
    for s in t:
        dst = []
        for (u, v), a, block in zip(AX, s, FAC):
            row = {}
            for l, w in enumerate(block):
                if not w:
                    continue
                for (i, j), x in a.items():
                    if l // 2 == 0 and i >= HALVES[u] or (l % 2 == 0 and j >= HALVES[v]):
                        continue
                    p = i + l // 2 * HALVES[u]
                    q = j + l % 2 * HALVES[v]
                    if p < TARGET[u] and q < TARGET[v]:
                        accum(row, (p, q), w * x)
            dst.append(row)
        assert all(dst)
        z.append(tuple(dst))
    return z


def whole_change(t, op):
    h, i, j, x = op
    assert 0 <= i < TARGET[h] and 0 <= j < TARGET[h] and (i != j)
    for (side, l), a, b, v in zip(INC[h], (i, j), (j, i), (x, -x)):
        for term in t:
            row = term[side]
            plus = {(a, q) if l == 0 else (p, a): y for (p, q), y in row.items() if (p, q)[l] == b}
            add(row, plus, v)


def eliminate(t, cert):
    """Check six VW relations on the last 210 terms, then merge the U forms."""
    B = {int(i): {int(j): x for j, x in row.items()} for i, row in cert.items()}
    assert len(t) == 210 and len(B) == 6
    same = [i for i in range(105) if t[i][1:] == t[i + 105][1:]]
    assert same == [63, 64, 65, 93, 94, 95]
    assert B == {i + 105: {i: -1, i + 105: 1} for i in same}
    R = [(a.copy(), b, c) for a, b, c in t]
    for pivot, row in B.items():
        assert row[pivot] == 1 and row.keys() & B.keys() == {pivot}
        acc = {}
        for i, v in row.items():
            a, b, c = t[i]
            for j, x in b.items():
                for l, y in c.items():
                    accum(acc, (j, l), x * y * v)
            add(R[i][0], t[pivot][0], -v)
        assert not acc
    assert {i for i, (a, b, c) in enumerate(R) if not a} == set(B)
    return [s for s in R if s[0]]


def interpolation(plan, seed):
    lines = seed.read_text().splitlines()
    t = []
    for line in lines:
        x = list(map(Q, line.split()))
        assert len(x) == 21
        t.append((sparse(x[:6], 3), sparse(x[6:15], 3), sparse(x[15:], 3)))
    assert len(t) == 15 and exact((2, 3, 3), t) == (324, 2)
    for h, (A, B) in enumerate(plan['matrices']):
        t = matrix(t, h, A, B)
    # Move the two input norms to W before the Kronecker product.
    small = []
    for a, b, w in t:
        x = max(map(abs, a.values()))
        y = max(map(abs, b.values()))
        factors = (F(1, x), F(1, y), x * y)
        small.append(tuple({i: Q(u * v) for i, u in c.items()}
                           for c, v in zip((a, b, w), factors)))
    assert exact((2, 3, 3), small) == (324, 2)
    sizes = (2, 3, 3)
    big = []
    for left, right in itertools.product(strassen(), small):
        big.append(tuple({(i * sizes[u] + k, j * sizes[v] + l): x * y
                          for (i, j), x in r.items() for (k, l), y in s.items()}
                         for (u, v), r, s in zip(AX, left, right)))
    i, j = plan['idx']
    big = swap(swap(big, 0, i, 3, 4), 1, j, 5, 6)
    assert len(big) == 105 and exact((4, 6, 6), big) == (20736, 2)
    # At these boundary rows the last two signed block maps agree.
    boundary = [i for i, (_, b, w) in enumerate(big) if {k for k, j in b} == {5} and {m for m, j in w} == {3}]
    assert boundary == [63, 64, 65, 93, 94, 95]
    return big


def build(plan, inputs, seed):
    """Assemble the seven blocks and apply the certified reductions."""
    sm, b, c, e = inputs
    if plan['split'] == 2:
        sm = [(w, {(j, i): x for (i, j), x in v.items()}, u) for u, v, w in sm]
    a = swap(sm + move(sm, plan['split'], offset=3), 1, 5, plan['swap'], 6)
    p = interpolation(plan, seed)
    parts = [a, b, c, b, e, p, p]
    for h, seq in enumerate(plan['basis']):
        for axis, X, Y in seq:
            parts[h] = matrix(parts[h], axis, X, Y)
    combined = [item for term, grid in zip(parts, plan['outer']) for item in embed(term, grid)]
    assert len(combined) == 621
    for operation in plan['global']:
        whole_change(combined, operation)
    assert exact(TARGET, combined) == (853776, 2)
    return combined[:411] + eliminate(combined[411:], plan['VW'])


def main():
    files = {}
    with (ROOT / "inputs.csv").open(newline="") as stream:
        for record in csv.DictReader(stream):
            path = REPO / record["path"]
            assert hashlib.sha256(path.read_bytes()).hexdigest() == record["sha256"], path
            files[record["file"]] = path
    inputs = subblocks(files)
    for name in ("shared", "direct"):
        recipe = json.loads((ROOT / name / "recipe.json").read_bytes())
        terms = build(recipe, inputs, files["2x3x3_15_interp.txt"])
        assert len(terms) == 615 and exact(TARGET, terms) == (853776, 2)
        assert unjson(coefficients(name)) == (TARGET, terms)
        print(name, "621 products, 6 VW pairs merged, 615 products match the JSON")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    main()

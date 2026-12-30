"""Build the practical and XOR inputs from the two grids. Python 3.10+."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
from math import gcd, prod
from functools import reduce
import json
from verify_family import specialize, prove

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
q = F

def read(path):
    return json.loads(path.read_bytes())

def rows(mmc):
    m, _, n = mmc['n']
    a = {k: [list(map(F, r)) for r in mmc[k]] for k in 'uvw'}
    a['w'] = [[r[m*j+i] for i in range(m) for j in range(n)] for r in a['w']]
    return a

def match(matrix, inverse, i, start, target):
    # Normalize one row by a chosen pivot. Compensate on the dual side.
    v = target / matrix[i][start]
    matrix[i] = [x*v for x in matrix[i]]
    inverse[i] = [x/v for x in inverse[i]]

def small(b):
    ref = rows(read(REPO / 'schemes/3x4x9_m80_Q.json'))
    family = read(HERE / 'family.json')
    prove(family)
    z = rows(specialize(family, '-2'))
    for i in range(80):
        for h in ('uw' if i < 72 else 'u'):
            r = ref[h][i]
            j = next(j for j, x in enumerate(r) if x)
            match(z[h], z['v'], i, j, r[j])
            assert z[h][i] == r
    for i, first in enumerate([-1, -1, 1, 0, 1, 1, 1, 0], 72):
        j = 4 if first else (8 if i == 75 else 5)
        match(z['v'], z['w'], i, j, first or (1 if i == 75 else -1))
    # Two equal V pairs yield two proportional U pairs by changing bases.
    aligned(z, F(-1, 2))
    for i in range(80):
        u, w = z['u'][i], z['w'][i]
        if i >= 72:
            u, w = primitive(u), primitive(w)
        yield change(u, b['row_u'], b['col_u']), change(w, b['row_w'], b['col_w'])


def encode(x):
    return int(x) if x.denominator == 1 else str(x)


def scaled(v, a):
    return [t * a for t in v]


def outer(a, b):
    return [t * s for t in a for s in b]


def subtract(a, b):
    return [u - v for u, v in zip(a, b)]


def change(data, L, R):
    """Return L X R^T in row-major order."""
    m, n = (len(L), len(R))
    left = [[sum((L[i][h] * data[h * n + j] for h in range(m))) for j in range(n)] for i in range(m)]
    return [sum((r[j] * v[j] for j in range(n))) for v in left for r in R]


def add(a, b, x):
    return [v + x * w for v, w in zip(a, b)]


def aligned(x, z):
    u, v, w = (x['u'], x['v'], x['w'])
    for a in (v, w):
        a[73] = [-y for y in a[73]]
    assert v[73] == v[76] and v[74] == v[78]
    u[73] = add(u[73], u[76], F(1, 4))
    w[76] = add(w[76], w[73], F(-1, 4))
    u[78] = add(u[78], u[74], F(-7, 4))
    w[74] = add(w[74], w[78], F(7, 4))
    u[78] = [F(-4, 3) * y for y in u[78]]
    w[78] = [F(-3, 4) * y for y in w[78]]
    assert u[78] == u[31]
    u[74] = add(u[74], u[78], z)
    w[78] = add(w[78], w[74], -z)
    v[31] = add(v[31], v[78], F(1, 24))
    w[78] = add(w[78], w[31], F(-1, 24))
    return x


def primitive(r):
    d = reduce(lambda a, b: a // gcd(a, b) * b, (z.denominator for z in r), 1)
    v = [int(z * d) for z in r]
    h = reduce(gcd, v) * (1 if next((k for k in v if k)) > 0 else -1)
    return [a // h for a in v]
E = ((1, 0, 0), (0, 1, 0), (0, 0, 1), (0, 0, 0))
G = E[:3] + ((-1, -1, -1),)
P = ((1, 0), (0, 1), (1, 1), (1, -1))
cols = [s for s in product(range(3), repeat=3) if s.count(2) <= 1]


def triple(rows, choices):
    return [prod((rows[a][s[a]] for a in range(3))) for s in choices]


def cube(b):
    """Keep columns with at most one coordinate equal to 2."""
    Q = b['q']
    colors = b['colors']

    def color(t):
        return colors[t[0]][t[1]][t[2]]

    def vertex(axis, i, j, l):
        v = [i, j]
        v.insert(axis, l)
        return v

    def lift(v, active, replace, base, indices):
        rows = [base[a][t] for a, t in enumerate(v)]
        rows[active] = replace
        return triple(rows, indices)
    binary = list(product(range(2), repeat=3))
    for v in product(range(4), repeat=3):
        h = color(v)
        x = triple([P[t] for t in v], binary)
        y = triple([Q[a][t] for a, t in enumerate(v)], cols)
        for g in range(4):
            if g != h:
                yield (outer(subtract(E[g], E[h]), x), outer(G[g], y))
    weights = (2, 2, 1)
    for a, i, j in product(range(3), range(4), range(4)):
        v = vertex(a, i, j, 0)
        c = [color(vertex(a, i, j, l)) for l in range(4)]
        assert sorted(c) == [0, 1, 2, 3]

        def left(k):
            row = subtract(E[c[k]], E[c[3]])
            vec = lift(v, a, P[k], [P, P, P], binary)
            return outer(scaled(row, weights[k]), vec)

        def right(k, l):
            return outer(G[c[k]], lift(v, a, Q[a][l], Q, cols))
        for k, l in [(1, 2), (0, 2), (0, 1)]:
            yield (subtract(left(k), left(l)), subtract(right(k, l), right(l, k)))


def solve(pairs, dims):
    """Solve for all V coefficients together by sparse rational elimination."""
    m, k, n = dims
    r = len(pairs)
    rows = [{} for _ in range(m * k * m * n)]
    for t, (U, W) in enumerate(pairs):
        for i, x in enumerate(U):
            if not x:
                continue
            for j, y in enumerate(W):
                if y:
                    rows[i * m * n + j][t] = x * y
    for i, a, b in product(range(m), range(k), range(n)):
        rows[(i * k + a) * m * n + i * n + b][r + a * n + b] = 1
    pivots = {}
    for row in sorted(rows, key=len):
        while row:
            t = min(row)
            if t >= r:
                raise ValueError('Inconsistent equations')
            h = row.pop(t)
            if t not in pivots:
                pivots[t] = {l: F(x, h) for l, x in row.items()}
                break
            for l, x in pivots[t].items():
                val = row.get(l, 0) - h * x
                if val:
                    row[l] = val
                else:
                    row.pop(l, None)
    if len(pivots) != r:
        raise ValueError('Dependent pairs U,W')
    out = [None] * r
    for t in reversed(range(r)):
        v = [0] * (k * n)
        for l, x in pivots[t].items():
            if l >= r:
                v[l - r] += x
            else:
                for a, c in enumerate(out[l]):
                    if c:
                        v[a] -= c * x
        out[t] = v
    return out


def reconstruct(b):
    dims = b['n']
    raw = list(cube(b) if dims[1] == 8 else small(b))
    assert len(raw) == len(b['scale'])
    pairs = [(scaled(u, q(a)), scaled(w, q(c))) for (u, w), (a, c) in zip(raw, b['scale'])]
    vs = solve(pairs, dims)

    def serial(rows):
        return [list(map(encode, v)) for v in rows]
    return dict(n=dims, m=len(pairs), u=serial((u for u, w in pairs)), v=serial(vs), w=serial((w for u, w in pairs)))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O')
    for label, name in [('practical', '3x4x9_m80_practical'), ('xor', '3x8x20_m336_xor')]:
        param = read(HERE / (label + '.json'))
        if label == 'xor':
            assert all(param['colors'][i][j][k] == (i ^ j ^ k)
                       for i, j, k in product(range(4), repeat=3))
        result = reconstruct(param)
        m, k, n = result['n']
        result['w'] = [[r[i*n+j] for j in range(n) for i in range(m)] for r in result['w']]
        if result != read(HERE.parent / 'inputs' / (name + '.json')):
            raise ValueError(f'Input mismatch for {label}')
        print(label, result['m'], 'products, all coefficients recovered')

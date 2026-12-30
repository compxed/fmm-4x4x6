"""Reconstruct the 24 inner schemes from the local sources."""
import json
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path

from construction.grid_variants import rebuild as g

D = Path(__file__).resolve().parent / 'inputs'
SEEDS = D.parents[1] / 'coordinates' / 'blocks' / 'seeds'
key, fmt = (g.shape, g.fmt)


def source(name):
    """Reuse the seven text seeds from the previous release."""
    return (SEEDS if name.endswith('.txt') else D) / name


def read(p):
    return json.loads(p.read_bytes())


def load_dense(p):
    data = read(p)
    if 'u_sparse' not in data:
        return g.unjson(p)
    m, k, n = dims = tuple(data['n'])
    terms = []
    for j in range(data['m']):
        out = []
        for ch, d in zip('uvw', (k, n, m)):
            row = data[ch + '_sparse'][str(j)]
            r = {}
            for i, x in zip(row['i'], row['c'], strict=True):
                pos = (i % m, i // m) if ch == 'w' else divmod(i, d)
                assert pos not in r and 0 <= i < (m * k if ch == 'u' else k * n if ch == 'v' else m * n)
                if g.Q(x):
                    r[pos] = g.Q(x)
            out.append(r)
        terms.append(tuple(out))
    return dims, terms


def inverse(matrix):
    """Gauss-Jordan elimination over Q for the small extension basis."""
    n = len(matrix)
    a = [[F(x) for x in r] + [F(i == j) for j in range(n)] for i, r in enumerate(matrix)]
    for j in range(n):
        pos = next((i for i in range(j, n) if a[i][j]))
        a[j], a[pos] = (a[pos], a[j])
        a[j] = [x / a[j][j] for x in a[j]]
        for i in range(n):
            if i != j and a[i][j]:
                a[i] = [x - a[i][j] * y for x, y in zip(a[i], a[j])]
    return [r[n:] for r in a]


def dual():
    """Srikanth Putumbaka's 5x9x12 plan, expanded with the given local inputs."""
    spec = read(D / 'pu_plans.json')['5x9x12']
    L, calls = (spec['outer_terms'], spec['calls'])
    extend = [t for _, ids, *_, size in calls if size[0] == 3 for t in ids]
    assert len(extend) == 36
    # The 36 extended V rows form a basis. Its inverse transpose gives
    # their duals, which supply the extra row of the 5x9x12 product.
    duals = dict(zip(extend, zip(*inverse([L[t][1] for t in extend]))))
    out = []
    for side, ids, A, B, C, N in calls:
        assert side == 0 and A == list(range(N[0])) and (B == [0, 1, 2]) and (C == [[i, 0] for i in ids])
        u0 = L[ids[0]][0]
        pivot = next((i for i, v in enumerate(u0) if v))
        alpha = {t: F(L[t][0][pivot], u0[pivot]) for t in ids}
        assert all((L[t][0] == [alpha[t] * v for v in u0] for t in ids))
        extra = {}
        if N[0] == 3:
            d = duals[ids[0]]
            pos = next((i for i, v in enumerate(d) if v))
            # Factor the 3x12 duals in this call along one common vector.
            col = pos % 12
            vec = d[col::12]
            for t in ids:
                z = duals[t]
                extra[t] = [z[i] / d[pos] for i in range(pos // 12 * 12, (pos // 12 + 1) * 12)]
                assert all((z[12 * j + l] == vec[j] * extra[t][l] for l in range(12) for j in range(3)))
        inn = atom(tuple(N))
        for x, y, z in inn:
            u, v, w = (defaultdict(int), defaultdict(int), defaultdict(int))
            for (i, j), val in x.items():
                for h, c in enumerate(u0 if i < 2 else vec):
                    if c:
                        u[2 * i + h // 3, 3 * j + h % 3] += g.Q(val * c)
            for (j, a), val in y.items():
                t = ids[a]
                for h, c in enumerate(L[t][1]):
                    if c:
                        v[3 * j + h // 12, h % 12] += g.Q(val * alpha[t] * c)
            for (i, a), val in z.items():
                t = ids[a]
                if i < 2:
                    for h, c in enumerate(L[t][2]):
                        if c:
                            w[2 * i + h % 2, h // 2] += g.Q(val * c)
                else:
                    for l, c in enumerate(extra[t]):
                        if c:
                            w[4, l] += g.Q(val * c / alpha[t])
            out.append(tuple(({p: g.Q(c) for p, c in row.items() if c} for row in (u, v, w))))
    return out


@lru_cache(None)
def atom(d):
    if d != g.norm(d):
        return g.permute(atom(g.norm(d)), g.norm(d), d)
    if d == (3, 3, 3):
        return g.unjson(D / '3x3x3_m23_Z.json')[1]
    if d == (2, 3, 6):
        a = atom((2, 3, 3))
        return a + g.shift(a, 2, 3)
    if d == (2, 2, 2):
        return g.strassen()
    path = unique(fmt(d) + '_*.txt')
    actual, terms = g.seed(path)
    assert actual == d
    return terms


def shortened(dims):
    base = tuple(((v + 1) // 2 for v in dims))
    result = []
    for term in g.strassen():
        sizes = list(base)
        for axis, dim in enumerate(dims):
            if dim % 2 and any((all((ij[j] == 1 for ij in term[k])) for k, j in g.INC[axis])):
                sizes[axis] -= 1
        z, _ = g.merge([term], None, [sizes], base, dims, lookup=atom)
        result += z
    return result


def shared(source, dims, sizes, axis):
    """Group proportional terms of one outer factor along the opposite axis."""
    shape, terms = g.unjson(source)
    parts = g.permute(terms, shape, dims)
    factor = (1, 2, 0)[axis]
    blocks = defaultdict(list)
    for t in parts:
        row = t[factor]
        line = tuple(sorted(((p, F(x, row[min(row)])) for p, x in row.items())))
        blocks[line].append(t)
    target = tuple((x * y for x, y in zip(dims, sizes)))
    output = []
    for chosen in blocks.values():
        sub, _ = g.merge(chosen, axis, [sizes] * len(chosen), sizes, target, lookup=atom)
        output.extend(sub)
    return output


def unique(pattern):
    folder = SEEDS if pattern.endswith('.txt') else D
    p, = folder.glob(pattern)
    return p


def small(f):
    d = key(f)
    if f == '5x9x12':
        return dual()
    if f == '5x8x11':
        src, terms = load_dense(unique('orly_*m311.json'))
        return g.permute(terms, src, d)
    if f in ('5x7x12', '6x7x12', '8x8x9'):
        return shortened(d)
    if f == '6x11x18':
        return shared(unique('source_2x3x11-*'), (2, 11, 3), (3, 1, 6), 1)
    if f == '8x9x9':
        return shared(unique('3x3x4-*fed2992*'), (4, 3, 3), (2, 3, 3), 0)
    kron = {
        '8x8x8': ((2, 2, 2), (4, 4, 4)),
        '8x9x18': ((2, 3, 3), (4, 3, 6)),
        '6x12x18': ((2, 4, 3), (3, 3, 6)),
    }
    if f in kron:
        a, b = kron[f]
        return g.kron(atom(a), atom(b), b)
    src, terms = load_dense(unique('source_' + f + '-*'))
    assert src == d
    return terms

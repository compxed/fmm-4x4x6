"""Reconstruct the 13 improved counts and the 25 equal-count replacements.

Python 3.10+ standard library. Run from any directory. Reconstructs from
the listed input factors and block plans without reading the target files
until comparison. Independent algebraic verification is in verify.py.
"""
import argparse
import csv
import gzip
import hashlib
import json
import math
import tempfile
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache, reduce
from itertools import permutations, product
from math import gcd, isqrt, prod
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
INPUTS = {}

@lru_cache(None)
def Q(x):
    if type(x) == int:
        return x
    a = F(x)
    return int(a) if a.denominator == 1 else a


def lcm(a, b):
    return a // math.gcd(a, b) * b


def sparse(row, w, swap=False):
    return {(j % w, j // w) if swap else divmod(j, w): Q(v) for j, v in enumerate(row) if v and Q(v)}


def unjson(path):
    p = Path(path)
    z = json.loads(gzip.decompress(p.read_bytes()) if p.suffix == '.gz' else p.read_bytes())
    m, k, n = z.get('n', z.get('dimension'))
    r = z.get('m', z.get('rank'))
    assert [len(z[q]) for q in 'uvw'] == [r] * 3
    assert all((len(row) == n0 for q, n0 in zip('uvw', (m * k, k * n, m * n)) for row in z[q]))
    return ((m, k, n), [(sparse(u, k), sparse(v, n), sparse(w, m, True)) for u, v, w in zip(z['u'], z['v'], z['w'])])


def primitive(row):
    d = reduce(lcm, {x.denominator for x in row.values()}, 1)
    v = {p: x.numerator * (d // x.denominator) for p, x in row.items()}
    g = reduce(gcd, v.values(), 0)
    return ({p: w // g for p, w in v.items()}, F(g, d))


def cube_multiple(n):
    """Smallest positive D for which n divides D cubed."""
    d, p = (1, 2)
    while p * p <= n:
        exponent = 0
        while n % p == 0:
            exponent += 1
            n //= p
        d *= p ** ((exponent + 2) // 3)
        p += 1
    return d * n

@lru_cache(None)
def divisors(n):
    low = [i for i in range(1, isqrt(n) + 1) if n % i == 0]
    return low + [n // i for i in reversed(low) if i * i < n]

@lru_cache(None)
def choose(N, D, profiles):
    peaks = [hist[-1][0] for hist in profiles]
    unit = [{D // w: c for w, c in hist if D % w == 0} for hist in profiles]

    def cost(triple):
        a, b, c = triple
        peak = max(a * peaks[0], b * peaks[1], c * peaks[2])
        ones = unit[0].get(a, 0) + unit[1].get(b, 0) + unit[2].get(c, 0)
        return (max(2 * D, peak), -ones, peak, triple)
    return min(((a, b, N // a // b) for a in divisors(N) for b in divisors(N // a)), key=cost)

@lru_cache(None)
def coeff(x, m, d):
    return Q(F(x * m, d))


def optimize(terms):
    """Preserve each simple tensor and minimize the common denominator."""
    work = []
    L = 1
    for term in terms:
        rows, scales = zip(*(primitive(row) for row in term))
        weight = prod(scales)
        L = lcm(L, weight.denominator)
        work.append((rows, weight))
    D = cube_multiple(L)
    result = []
    for rows, w in work:
        N = w * D ** 3
        assert N.denominator == 1 and N > 0
        profiles = tuple((tuple(sorted(Counter(map(abs, r.values())).items())) for r in rows))
        abc = choose(int(N), D, profiles)
        assert prod(abc) == N
        result.append(tuple(({p: coeff(x, a, D) for p, x in r.items()} for r, a in zip(rows, abc))))
    return (result, D)
AX = ((0, 1), (1, 2), (0, 2))
INC = (((2, 0), (0, 0)), ((0, 1), (1, 0)), ((1, 1), (2, 1)))


def fmt(t):
    return 'x'.join(map(str, t))


def shape(s):
    return tuple(map(int, s.split('x')))


def norm(t):
    return tuple(sorted(t))


def permute(ts, src, dst):
    if src == dst:
        return ts
    p = next((y for y in permutations(range(3)) if tuple((src[i] for i in y)) == dst))
    idx = [(AX.index(norm((p[i], p[j]))), p[i] > p[j]) for i, j in AX]
    return [tuple(({(j, i): x for (i, j), x in r[z].items()} if swap else r[z] for z, swap in idx)) for r in ts]


def seed(path):
    if path.suffix == '.json':
        return unjson(path)
    m, k, n = shape(path.name.split('_')[0])
    out = []
    for line in path.read_text().splitlines():
        if not line.strip() or line.startswith('#'):
            continue
        row = [Q(v) for v in line.split()]
        assert len(row) == m * k + k * n + m * n
        out.append((sparse(row[:m * k], k), sparse(row[m * k:m * k + k * n], n), sparse(row[m * k + k * n:], n)))
    return ((m, k, n), out)


def strassen():
    table = [((1, 0, 0, 1), (1, 0, 0, 1), (1, 0, 0, 1)), ((0, 0, 1, 1), (1, 0, 0, 0), (0, 0, 1, -1)), ((1, 0, 0, 0), (0, 1, 0, -1), (0, 1, 0, 1)), ((0, 0, 0, 1), (-1, 0, 1, 0), (1, 0, 1, 0)), ((1, 1, 0, 0), (0, 0, 0, 1), (-1, 1, 0, 0)), ((-1, 0, 1, 0), (1, 1, 0, 0), (0, 0, 0, 1)), ((0, 1, 0, -1), (0, 0, 1, 1), (1, 0, 0, 0))]
    return [tuple((sparse(x, 2) for x in r)) for r in table]


def shift(terms, axis, by):
    out = []
    for term in terms:
        a = []
        for (i, j), z in zip(AX, term):
            a.append({(k + by * (axis == i), l + by * (axis == j)): v for (k, l), v in z.items()})
        out.append(tuple(a))
    return out


def blocks(t, axis, p):
    a = list(t)
    b = list(t)
    a[axis] = p
    b[axis] -= p
    return get(tuple(a)) + shift(get(tuple(b)), axis, p)


def kron(left, right, sz):
    out = []
    for a, b in product(left, right):
        out.append(tuple(({(i * sz[u] + k, j * sz[v] + l): x * y for (i, j), x in s.items() for (k, l), y in t.items()} for (u, v), s, t in zip(AX, a, b))))
    return out


def dot(a, b):
    return sum((u * v for u, v in zip(a, b)))


def basis(e, f):
    """Change dual bases to put e and f on the final coordinate."""
    dot0 = dot(e, f)
    assert dot0
    j = next((i for i, v in enumerate(f) if v))
    keep = [i for i in range(len(e)) if i != j]
    A = [[int(i == k) - Q(F(e[i] * f[k], dot0)) for k in range(len(e))] for i in keep] + [[Q(F(v, dot0)) for v in f]]
    B = [[int(i == k) - Q(F(int(k == j) * f[i], f[j])) for k in range(len(e))] for i in keep] + [list(e)]
    assert all((dot(p, q) == int(u == v) for u, p in enumerate(A) for v, q in enumerate(B)))
    return (A, B)


def along(s, j, P):
    a = defaultdict(int)
    for pos, x in s.items():
        for i, row in enumerate(P):
            c = row[pos[j]]
            if c:
                dst = (pos[0], i) if j == 1 else (i, pos[1])
                a[dst] += c * x
    return {i: Q(v) for i, v in a.items() if v}


def rotated(outer, plan):
    """After each dual change, shrink a block if either incident factor allows it."""
    rows = [list(r) for r in outer]
    sizes = [list(plan['base']) for _ in rows]
    for axis, ((e, f), delta) in enumerate(zip(plan['EF'], plan['remove'])):
        if not delta:
            continue
        hits = 0
        for i, r in enumerate(rows):
            hit = False
            for (k, j), P in zip(INC[axis], basis(e, f)):
                r[k] = along(r[k], j, P)
                hit |= all((pos[j] == len(e) - 1 for pos in r[k]))
            if hit:
                sizes[i][axis] -= delta
                hits += 1
        assert hits == plan['h'][axis]
    return (rows, sizes)


def merge(items, axis, sizes, base, dims, *, lookup=None):
    """Keep the shared factor and concatenate along its missing axis."""
    width = [max((t[a] for t in sizes)) for a in range(3)]
    if axis is not None:
        width[axis] = sum((t[axis] for t in sizes))
    if not min(width):
        return ([], tuple(width))
    common = (1, 2, 0)[axis] if axis is not None else -1
    ratios = []
    for t in items:
        if common < 0:
            ratios.append(1)
            continue
        s = items[0][common]
        i = next(iter(s))
        h = Q(F(t[common][i], s[i]))
        assert t[common] == {p: h * c for p, c in s.items()}
        ratios.append(h)

    def maps(z):
        u, v = AX[z]
        map0 = {}
        for i, j in product(range(width[u]), range(width[v])):
            point = [0, 0, 0]
            point[u] = i
            point[v] = j
            index = 0
            if z != common and axis is not None:
                while point[axis] >= sizes[index][axis]:
                    point[axis] -= sizes[index][axis]
                    index += 1
                if point[u] >= sizes[index][u] or point[v] >= sizes[index][v]:
                    map0[i, j] = []
                    continue
            c = ratios[index] if axis is not None and z == INC[axis][0][0] else 1
            L = []
            for (h, k), value in items[index][z].items():
                a = h * base[u] + point[u]
                b = k * base[v] + point[v]
                if a < dims[u] and b < dims[v]:
                    L.append(((a, b), c * value))
            map0[i, j] = L
        return map0
    M = [maps(z) for z in range(3)]
    result = []
    if lookup is None:
        lookup = get
    for part in lookup(tuple(width)):
        term = []
        for z, r in enumerate(part):
            a = defaultdict(int)
            for ij, x in r.items():
                for dst, v in M[z][ij]:
                    a[dst] += v * x
            term.append({ij: Q(v) for ij, v in a.items() if v})
        if all(term):
            result.append(tuple(term))
    return (result, tuple(width))


def auxiliary():
    """Build 8x9x24 by combining proportional output forms of the 75-product input."""
    raw = get((3, 8, 4))
    g = defaultdict(list)
    for t in raw:
        k = min(t[2])
        d = t[2][k]
        g[tuple(sorted(((p, F(x, d)) for p, x in t[2].items())))].append(t)
    assert Counter(map(len, g.values())) == {2: 15, 3: 15}
    terms = []
    for a in g.values():
        u, _ = merge(a, 1, [(3, 1, 6)] * len(a), (3, 1, 6), (9, 8, 24))
        terms += u
    return permute(terms, (9, 8, 24), (8, 9, 24))

@lru_cache(None)
def get(t):
    if t != norm(t):
        return permute(get(norm(t)), norm(t), t)
    m, k, n = t
    if m == 1:
        return [({(0, i): 1}, {(i, j): 1}, {(0, j): 1}) for i, j in product(range(k), range(n))]
    if t == (2, 2, 2):
        return strassen()
    if t == (4, 6, 6):
        return kron(get((2, 2, 2)), get((2, 3, 3)), (2, 3, 3))
    if t == (4, 6, 9):
        return blocks(t, 2, 6)
    if t == (2, 3, 6):
        return blocks(t, 2, 3)
    if t == (2, 9, 26):
        return blocks(t, 2, 10)
    if t == (8, 9, 24):
        return auxiliary()
    if t == (8, 9, 26):
        return blocks(t, 2, 24)
    # The 75-product input has 15 pairs and 15 triples of common outputs.
    if t == (3, 4, 8):
        return seed(INPUTS['3x4x8_75.txt'])[1]
    files = [p for name, p in INPUTS.items() if name.startswith(fmt(t) + '_')]
    if len(files) != 1:
        raise KeyError((t, files))
    sh, ts = seed(files[0])
    assert sh == t
    return ts


def direct(plan):
    outer = get((3, 4, 9))
    terms, sizes = rotated(outer, plan)
    groups = plan['groups']
    used = {i for _, *pair in groups for i in pair}
    assert len(used) == sum((len(g) - 1 for g in groups))
    units = groups + [[None, i] for i in range(len(terms)) if i not in used]
    dims = tuple(plan['dims'])
    result = []
    counts = Counter()
    for axis, *p in units:
        block, inner = merge([terms[i] for i in p], axis, [sizes[i] for i in p], plan['base'], dims)
        counts[fmt(norm(inner)), len(block)] += 1
        result += block
    assert len(result) == plan['cost'], (len(result), plan['cost'])
    return (permute(result, dims, norm(dims)), counts)


def construct(d, plans):
    p = plans[d]
    if 'join' not in p:
        return direct(p)
    axis, q, small = p['join']
    first, _ = construct(q, plans)
    target = shape(d)
    extra = tuple(small)
    parent = list(target)
    parent[axis] -= extra[axis]
    assert fmt(norm(parent)) == q and all((i == axis or v == extra[i] for i, v in enumerate(parent)))
    A = permute(first, shape(q), tuple(parent))
    B = shift(get(extra), axis, parent[axis])
    assert len(A) + len(B) == p['cost']
    return (A + B, Counter({(q, len(A)): 1, (fmt(norm(extra)), len(B)): 1}))

@lru_cache(None)
def atom(x):
    return str(x.numerator).encode() if x.denominator == 1 else b'"' + str(x).encode() + b'"'


def emit(path, t, terms):
    with open(path, 'wb') as raw, gzip.GzipFile(fileobj=raw, filename='', mode='wb', mtime=0, compresslevel=5) as f:
        f.write(('{"n":' + json.dumps(list(t)) + ',"m":' + str(len(terms))).encode())
        for z, (u, v) in enumerate(AX):
            f.write((',"' + 'uvw'[z] + '":[').encode())
            for ix, r in enumerate(terms):
                co = [b'0'] * (t[u] * t[v])
                for (i, j), x in r[z].items():
                    co[j * t[u] + i if z == 2 else i * t[v] + j] = atom(x)
                f.write((b',[' if ix else b'[') + b','.join(co) + b']')
            f.write(b']')
        f.write(b'}\n')

@lru_cache(None)
def balanced(N, peaks):
    triples = ((a, b, N // a // b) for a in range(1, N + 1) if N % a == 0 for b in range(1, N // a + 1) if N // a % b == 0)
    return min(triples, key=lambda t: max((x * y for x, y in zip(t, peaks))))


def rescale(terms, D):
    out = []
    for term in terms:
        rows, scales = zip(*(primitive(row) for row in term))
        z = math.prod(scales) * D ** 3
        assert z.denominator == 1 and z > 0
        factors = balanced(int(z), tuple((max(map(abs, row.values())) for row in rows)))
        out.append(tuple(({p: Q(F(w * a, D)) for p, w in row.items()} for row, a in zip(rows, factors))))
    return out


def piece(d):
    return (d, get(d))


def glue(parts, axis):
    d = list(parts[0][0])
    d[axis] = 0
    ts = []
    for s, t in parts:
        assert all((i == axis or s[i] == d[i] for i in range(3)))
        ts.extend(shift(t, axis, d[axis]))
        d[axis] += s[axis]
    return (tuple(d), ts)


def xor_sums():
    base = piece((3, 8, 20))
    c3 = ((3, 3, 6), rescale(get((3, 3, 6)), 4))
    tails = {0: [], 1: [piece((3, 1, 20))], 2: [glue([piece((3, 2, 5))] * 4, 2)], 3: [glue([c3] * 3 + [piece((3, 3, 2))], 2)], 4: [glue([piece((3, 4, 6))] + [piece((3, 4, 7))] * 2, 2)], 7: [glue([piece((3, 7, 16)), piece((3, 7, 4))], 2)]}
    for a in range(1, 5):
        for c, tail in tails.items():
            if 8 < 8 * a + c <= 32:
                yield (glue([base] * a + tail, 1), str(a) + ' × 336' + (' + ' + str(len(tail[0][1])) if c else ''))
    small, terms = seed(INPUTS['3x4x8_m72_Q.json'])
    b4 = ((3, 8, 4), permute(rescale(terms, 6), small, (3, 8, 4)))
    b5 = piece((3, 8, 5))
    b6 = ((3, 8, 6), blocks((3, 8, 6), 1, 4))
    b9 = ((3, 8, 9), blocks((3, 8, 9), 1, 4))
    b12 = ((3, 8, 12), rescale(get((3, 8, 12)), 4))
    for extra in ([b4], [b5], [b6], [b4, b4], [b9], [b5, b5], [b12]):
        yield (glue([base] + extra, 2), '336 + ' + ('2 × 80' if extra == [b9] else ' + '.join((str(len(v)) for s, v in extra))))


def build():
    plans = json.loads((HERE / 'plan.json').read_bytes())
    for name in sorted(plans, key=shape):
        terms, _ = construct(name, plans)
        terms, _ = optimize(terms)
        yield name, terms
    for (dims, terms), _ in xor_sums():
        yield fmt(norm(dims)), permute(terms, dims, norm(dims))


def main():
    if not __debug__:
        raise SystemExit('Run without -O so the construction checks are active.')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, help='also copy reconstructed MMC files here')
    args = parser.parse_args()
    with (HERE / 'inputs.csv').open() as stream:
        for record in csv.DictReader(stream):
            path = REPO / record['path']
            if hashlib.sha256(path.read_bytes()).hexdigest() != record['sha256']:
                raise ValueError(f'Input checksum mismatch for {path.name}')
            INPUTS[path.name] = path
    with (HERE / 'results.csv').open() as stream:
        results = {r['format']:r for r in csv.DictReader(stream)}
    if len(results) != 38:
        raise ValueError('Expected 38 different formats')
    if args.out:
        args.out.mkdir(exist_ok=True, parents=True)
    with tempfile.TemporaryDirectory() as folder:
        for name, terms in build():
            record = results.pop(name)
            if len(terms) != int(record['products']):
                raise ValueError(f'Product count mismatch for {name}')
            target = REPO / record['json']
            local = Path(folder) / target.name
            emit(local, shape(name), terms)
            raw = gzip.decompress(local.read_bytes())
            if (hashlib.sha256(raw).hexdigest() != record['json_sha256']
                    or raw != gzip.decompress(target.read_bytes())):
                raise ValueError(f'Coefficient mismatch for {name}')
            if args.out:
                with (args.out / local.name).open('xb') as dest:
                    dest.write(local.read_bytes())
            print(name, len(terms), 'OK', flush=True)
    if results:
        raise ValueError(f'Missing formats {list(results)}')


if __name__ == '__main__':
    main()

"""Common sums for U, V and W. Exact symbolic check by expansion. Python 3.10+."""
from fractions import Fraction as F
import gzip
import itertools
import json
from pathlib import Path
from collections import defaultdict
from random import Random
from heapq import heappop, heappush

ROOT = Path(__file__).resolve().parent


def coefficients(name):
    if name not in ('shared', 'direct'):
        raise ValueError(name)
    folder = ROOT.parents[1] / 'schemes'
    if name == 'direct':
        folder = folder / 'direct'
    return folder / '7x11x12_m615_Q.json.gz'


def load_plan(name='shared', *, optimized=True):
    """Load the selected addition schedule, defaulting to the fast shared plan."""
    if name not in ('shared', 'direct'):
        raise ValueError(name)
    filename = 'sums-fast.json.gz' if optimized else 'sums.json.gz'
    return json.loads(gzip.decompress((ROOT / name / filename).read_bytes()))


def load(path):
    path = Path(path)
    c = path.read_bytes()
    if path.suffix == '.gz':
        c = gzip.decompress(c)
    z = json.loads(c)
    m, k, n = z.get('n', z.get('dimension'))
    r = z.get('m', z.get('rank'))
    assert [m, k, n, r] == [7, 11, 12, 615]

    def parse(row):
        return {j: F(x) for j, x in enumerate(row) if x}
    u, v, w = [list(map(parse, z[h])) for h in 'uvw']
    assert len(u) == len(v) == len(w) == r
    return ((m, k, n, r), u, v, w)


def expressions(path):
    (m, k, n, r), u, v, w = load(path)
    c = [{} for _ in range(m * n)]
    # Fold uniform input factors into W and convert column-major W to row-major output.
    for i, term in enumerate(zip(u, v, w)):
        q = F(1)
        for f in term[:2]:
            common = set(map(abs, f.values()))
            if len(common) == 1:
                a = common.pop()
                if a != 1:
                    for j in f:
                        f[j] /= a
                    q *= a
        for index, x in term[2].items():
            c[index % m * n + index // m][i] = q * x
    return [(m * k, u), (k * n, v), (r, c)]


def parts(row):
    g = defaultdict(list)
    for i, x in row.items():
        g[abs(x)].append((i, 1 if x > 0 else -1))
    return g


def pairs(row):
    for group in parts(row).values():
        for (i, s), (j, t) in itertools.combinations(sorted(group), 2):
            yield (i, j, s * t)


def build(n, table, seed):
    """Greedily share signed pairs, breaking frequency ties with a fixed seed."""
    rng = Random(seed)
    rows = [d.copy() for d in table]
    active = defaultdict(set)
    heap = []

    def record(key):
        length = len(active[key])
        if length > 1:
            heappush(heap, (-length, rng.random(), key))
    for h, row in enumerate(rows):
        for key in pairs(row):
            active[key].add(h)
    for key in sorted(active):
        record(key)
    ops = []
    while heap:
        mx, _, key = heappop(heap)
        if -mx != len(active[key]):
            continue
        i, j, s = key
        refs = sorted(active[key])
        z = n + len(ops)
        ops.append([i, j, s])
        new = set()
        for h in refs:
            row = rows[h]
            a = row[i]
            assert row[j] == s * a
            # Only pairs involving i or j change.
            for k, b in row.items():
                if abs(a) != abs(b):
                    continue
                if k != i:
                    active[min(i, k), max(i, k), 1 if a == b else -1].discard(h)
                if k != j:
                    active[min(j, k), max(j, k), 1 if b == s * a else -1].discard(h)
            del row[i], row[j]
            for k, b in row.items():
                if abs(a) == abs(b):
                    p = (k, z, 1 if a == b else -1)
                    active[p].add(h)
                    new.add(p)
            row[z] = a
        for p in sorted(new):
            record(p)
        if not heap:
            break
        # Refresh stale frequencies before choosing another pair.
        while heap and -heap[0][0] != len(active[heap[0][2]]):
            _, _, p = heappop(heap)
            record(p)
    output = []
    for row in rows:
        output.append([[str(scale), [sgn * (idx + 1) for idx, sgn in group]] for scale, group in parts(row).items()])
    return dict(inputs=n, shared=ops, output=output)


def counts(stage):
    out = stage['output']
    adds = len(stage['shared']) + sum(sum(len(y) for _, y in g) - 1 for g in out)
    scales = sum(d != '1' for g in out for d, _ in g)
    return (adds, scales)


def expand(stage):
    nodes = [{i: 1} for i in range(stage['inputs'])]

    def plus(res, other, x):
        for i, v in other.items():
            w = res.get(i, 0) + x * v
            if w:
                res[i] = w
            else:
                res.pop(i, None)
    for a, b, sign in stage['shared']:
        v = nodes[a].copy()
        plus(v, nodes[b], sign)
        nodes.append(v)
    out = []
    for row in stage['output']:
        v = {}
        for d, group in row:
            for tag in group:
                assert tag != 0
                plus(v, nodes[abs(tag) - 1], F(d) if tag > 0 else -F(d))
        out.append(v)
    return out


def verify(path, plan):
    source = expressions(path)
    assert len(source) == len(plan) == 3
    for (n, rows), stage in zip(source, plan):
        assert n == stage['inputs']
        assert rows == expand(stage)
    return tuple(map(sum, zip(*map(counts, plan))))


def evaluate(stage, values):
    x = list(values)
    r = []
    if len(x) != stage['inputs']:
        raise ValueError('input size')
    for a, b, sign in stage['shared']:
        x.append(x[a] + x[b] if sign == 1 else x[a] - x[b])
    for blocks in stage['output']:
        total = None
        for scale, g in blocks:
            z = x[g[0] - 1] if g[0] > 0 else -x[-g[0] - 1]
            for i in g[1:]:
                z = z + x[i - 1] if i > 0 else z - x[-i - 1]
            if scale != '1':
                z = z * F(scale)
            total = z if total is None else total + z
        r.append(total)
    return r


def multiply(A, B, plan):
    """Multiply 7x11 by 11x12. A and B are flat in row-major order."""
    a = evaluate(plan[0], A)
    b = evaluate(plan[1], B)
    return evaluate(plan[2], [u * v for u, v in zip(a, b)])

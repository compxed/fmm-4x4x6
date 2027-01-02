"""Rebuild grouped bilinear algorithms over Q. Standard library only.
Rows of U and V are in row-major order. W is in column-major order.
"""

import json
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import permutations


def fmt(d):
    return "x".join(map(str, sorted(d)))


def tup(s):
    return tuple(map(int, s.split("x")))


def num(x):
    if type(x) == int:
        return x
    x = Fraction(x)
    return int(x) if x.denominator == 1 else x


def div(x, y):
    if y == 1:
        return x
    if y == -1:
        return -x
    return num(Fraction(x, y))


def nz(a):
    return {k: num(x) for k, x in a.items() if x}


def line(a):
    h = a[min(a)]
    return tuple(sorted((k, div(x, h)) for k, x in a.items()))


def permute(ts, src, dst):
    if tuple(src) == tuple(dst):
        return ts
    p = next(p for p in permutations(range(3)) if tuple(src[j] for j in p) == tuple(dst))
    ax = [(0, 1), (1, 2), (0, 2)]
    cfg = [(ax.index(tuple(sorted((p[i], p[j])))), p[i] > p[j]) for i, j in ax]
    return [
        tuple(({(j, i): x for (i, j), x in r[z].items()} if swap else r[z]) for z, swap in cfg)
        for r in ts
    ]


def factor(A):
    # Repeated exact rank-one elimination of nonzero pivots.
    A = nz(A)
    result = []
    while A:
        i, j = min(A, key=lambda k: (abs(A[k]) != 1, abs(A[k]), k))
        u = {r: x for (r, c), x in A.items() if c == j}
        v = {c: div(x, A[i, j]) for (r, c), x in A.items() if r == i}
        result.append((u, v))
        for r, x in u.items():
            for c, y in v.items():
                A[r, c] = A.get((r, c), 0) - x * y
        A = nz(A)
    return result


def load(raw):
    return [tuple({(i, j): num(x) for i, j, x in row} for row in t) for t in raw["terms"]]


def dense(d, terms):
    a, b, c = d
    rec = {"n": d, "m": len(terms)}
    for k, j, size, h in zip("uvw", range(3), (a * b, b * c, a * c), (b, c, a)):
        rows = []
        for t in terms:
            r = [0] * size
            for (i, l), v in t[j].items():
                r[i * h + l if j != 2 else l * h + i] = v if type(v) == int else str(v)
            rows.append(r)
        rec[k] = rows
    return json.dumps(rec, separators=(",", ":")).encode()


def invcheck(x, y):
    assert len(x) == len(y) and all(
        sum(a * b for a, b in zip(u, v, strict=True)) == int(i == j)
        for i, u in enumerate(x)
        for j, v in enumerate(y)
    )


def trans(P, axis, x):
    val = defaultdict(int)
    for (i, j), v in P.items():
        for h, row in enumerate(x):
            if axis == 0:
                val[h, j] += row[i] * v
            else:
                val[i, h] += row[j] * v
    return nz(val)


def decode_layers(L, d):
    res = []
    offset = 0
    for A, B in L:
        X = [[num(x) for x in r] for r in A]
        Y = [[num(x) for x in r] for r in B]
        assert all(len(r) == d for r in X + Y)
        invcheck(X, Y)
        res.append((X, Y, offset))
        offset += len(X)
    return res, offset


def grouped(plan, raw):
    """Factor the sum for each common output before constructing the inner product."""
    p, b, q = raw["d"]
    L, m = decode_layers(plan["left"], p)
    R, n = decode_layers(plan["right"], q)
    middle, k = decode_layers(plan["middle"], b)
    assert [m, k, n] == plan["shape"]
    gg = defaultdict(list)
    for u, v, w in load(raw):
        gg[line(w)].append((u, v, w[min(w)]))
    for norm, group in gg.items():
        W = dict(norm)

        # A layer is unnecessary when either the incoming or outgoing form vanishes.
        def keep(P, axis, W=W, group=group):
            return [
                (X, Y, l)
                for X, Y, l in P
                if trans(W, axis, Y) and any(trans(tri[axis], axis, X) for tri in group)
            ]

        left, right = keep(L, 0), keep(R, 1)
        if not left or not right:
            continue
        factors = []
        for A, H, pos in middle:
            partial = defaultdict(int)
            for u, v, scale in group:
                u, v = trans(u, 1, A), trans(v, 0, H)
                for (i, j), a in u.items():
                    for (l, h), x in v.items():
                        partial[(i, pos + j), (pos + l, h)] += a * x * scale
            factors += factor(partial)

        if not factors:
            continue
        yield (len(left), len(factors), len(right)), left, right, factors, W


def layerforms(left, right, factors, W):
    U, V, Z = {}, {}, {}
    for a, (x, y, off) in enumerate(left):
        for j, (u, v) in enumerate(factors):
            U[a, j] = {(off + i, k): z for (i, k), z in trans(u, 0, x).items()}
        tmp = trans(W, 0, y)
        for t, (r, s, tail) in enumerate(right):
            Z[a, t] = {(off + i, tail + l): z for (i, l), z in trans(tmp, 1, s).items()}
    for t, (r, s, tail) in enumerate(right):
        for j, (u, v) in enumerate(factors):
            V[j, t] = {(k, tail + l): z for (k, l), z in trans(v, 1, r).items()}
    return U, V, Z


def apply(row, rule):
    res = defaultdict(int)
    for ij, v in row.items():
        for ab, x in rule[ij].items():
            res[ab] += v * x
    return nz(res)


def expand(plan, raw, fetch):
    out = []
    counts = Counter()
    for group_id, (dims, L, R, F, W) in enumerate(grouped(plan, raw)):
        if str(group_id) in plan.get("permutations", {}):
            a, b, c = plan["permutations"][str(group_id)]
            assert all(sorted(v) == list(range(h)) for v, h in zip((a, b, c), dims))
            L, R, F = ([L[j] for j in a], [R[j] for j in c], [F[j] for j in b])
        rules = layerforms(L, R, F, W)
        counts[fmt(dims)] += 1
        for term in fetch(dims):
            cur = tuple(apply(r, s) for r, s in zip(term, rules))
            if all(cur):
                out.append(cur)
    assert counts == plan["child"], (counts, plan["child"])
    return permute(out, plan["shape"], sorted(plan["shape"]))


def reduce_terms(t, steps):
    for axis, relations in steps:
        drop = set()
        for pivot, weights in relations:
            dep = {int(i): num(v) for i, v in weights}
            assert dep[pivot] == 1 and pivot not in drop
            drop.add(pivot)
            test = defaultdict(int)
            for i, z in dep.items():
                for j, u in t[i][axis].items():
                    for k, v in t[i][(axis + 1) % 3].items():
                        test[j, k] += z * u * v
            assert not any(test.values())
        h = (axis + 2) % 3
        corr = {}
        for pivot, weights in relations:
            for i, v in weights:
                if i == pivot:
                    continue
                assert i not in drop
                if i not in corr:
                    corr[i] = defaultdict(int, t[i][h])
                for j, x in t[pivot][h].items():
                    corr[i][j] -= num(v) * x
        vals = []
        for i, z in enumerate(t):
            if i in drop:
                continue
            if i in corr:
                row = list(z)
                row[h] = nz(corr[i])
                z = tuple(row)
            if all(z):
                vals.append(z)
        t = vals
    return t

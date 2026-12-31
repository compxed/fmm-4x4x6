"""Exact coefficient assembly. W is stored by columns."""

import json, itertools, io
from fractions import Fraction as Q


def key(d):
    return "x".join(map(str, d))


def dims(k):
    return tuple(map(int, k.split("x")))


def norm(d):
    return key(sorted(d))


def clean(x):
    if isinstance(x, int):
        return x
    if isinstance(x, str):
        if "/" not in x:
            return int(x)
        if x.endswith("/1"):
            return int(x[:-2])
        return x
    if isinstance(x, list):
        x = Q(*x)
    if type(x) != Q:
        raise TypeError(type(x))
    return x.numerator if x.denominator == 1 else str(x)


def prod(x, y):
    if isinstance(x, int) and isinstance(y, int):
        return x * y
    if x == 1:
        return y
    if y == 1:
        return x
    return clean(Q(x) * Q(y))


def classic(d):
    a, b, c = d
    rs = [[], [], []]
    for i, j, k in itertools.product(range(a), range(b), range(c)):
        for t, n in enumerate([i * b + j, j * c + k, k * a + i]):
            rs[t].append({n: 1})
    return d, rs


def decode(j):
    d = tuple(j["n"])
    m = j["m"]
    rs = []
    for f, k in enumerate("uvw"):
        z = d[f] * d[(f + 1) % 3]
        if k in j:
            x = j[k]
            assert len(x) == m
            if type(x[0][0]) == dict:
                v = [{e["index"]: clean(e["value"]) for e in row} for row in x]
            else:
                assert all(len(row) == z for row in x)
                v = [
                    {i: clean(e) for i, e in enumerate(row) if e and e != "0"}
                    for row in x
                ]
        else:
            x = j[k + "_sparse"]
            assert len(x) == m
            if type(x) == list:
                v = [{i: clean(c) for i, c in row} for row in x]
            else:
                v = [
                    dict(zip(x[str(t)]["i"], map(clean, x[str(t)]["c"]), strict=True))
                    for t in range(m)
                ]
        assert all(min(r) >= 0 and max(r) < z for r in v)
        rs.append(v)
    return d, rs


def orient(block, dst, offset=(0, 0, 0), shape=None):
    old, a = block
    dst = tuple(dst)
    shape = tuple(shape or dst)
    if old == dst and shape == old and not any(offset):
        return block
    perm = next(
        p for p in itertools.permutations(range(3)) if tuple(old[i] for i in p) == dst
    )
    reverse = (perm[1] - perm[0]) % 3 == 2
    rs = []
    for t in range(3):
        q = (t + 1) % 3
        f = perm[q if reverse else t]
        n = old[(f + 1) % 3]
        shift = [
            (offset[t] + (i % n if reverse else i // n)) * shape[q]
            + offset[q]
            + (i // n if reverse else i % n)
            for i in range(old[f] * n)
        ]
        rs.append([{shift[i]: v for i, v in row.items()} for row in a[f]])
    return shape, rs


def add(b1, b2, axis):
    a, A = b1
    b, B = b2
    assert all(x == y for i, (x, y) in enumerate(zip(a, b)) if axis != i)
    c = list(a)
    c[axis] += b[axis]
    off = [0] * 3
    off[axis] = a[axis]
    return tuple(c), [
        l + r for l, r in zip(orient(b1, a, shape=c)[1], orient(b2, b, off, c)[1])
    ]


def kron(b1, b2):
    a, A = b1
    b, B = b2
    rs = []
    for f in range(3):
        g = (f + 1) % 3

        def pos(i, j):
            return (
                (i // a[g] * b[f] + j // b[g]) * a[g] * b[g]
                + i % a[g] * b[g]
                + j % b[g]
            )

        rs.append(
            [
                {pos(i, j): prod(x, y) for i, x in r.items() for j, y in s.items()}
                for r in A[f]
                for s in B[f]
            ]
        )
    return tuple(x * y for x, y in zip(a, b)), rs


def dense(block):
    d, a = block
    m = len(a[0])
    out = io.BytesIO()
    out.write(('{"n":[%d,%d,%d],"m":%d' % (*d, m)).encode())
    for i, k in enumerate("uvw"):
        n = d[i] * d[(i + 1) % 3]
        assert len(a[i]) == m
        out.write((',"%s":[' % k).encode())
        for t, row in enumerate(a[i]):
            if t:
                out.write(b",")
            b = [0] * n
            for j, x in row.items():
                b[j] = x
            out.write(json.dumps(b, separators=(",", ":")).encode("ascii"))
        out.write(b"]")
    out.write(b"}")
    return out.getvalue()

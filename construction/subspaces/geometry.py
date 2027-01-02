"""Enumerate projected pair nullities and certify rational maximisers."""

import tempfile, subprocess, gzip, json
from pathlib import Path

from itertools import combinations
from functools import lru_cache
import math
from recipe import pf
from secants import directions as de


def primitive(x):
    d = math.lcm(*(t.denominator for t in x))
    b = tuple(int(t * d) for t in x)
    g = math.gcd(*b)
    if not g:
        return b
    if next(t for t in b if t) < 0:
        g = -g
    return tuple(t // g for t in b)


def lead(w):
    return next(i for i, t in enumerate(w) if t)


def minus(y, x, j):
    if y[j] == 0:
        return y
    return primitive(tuple(a * x[j] - b * y[j] for a, b in zip(y, x)))


def append(K, u):
    for v in K:
        u = minus(u, v, lead(v))
    if not any(u):
        return K
    j = lead(u)
    return tuple(sorted([minus(v, u, j) for v in K] + [u], key=lead))


def space(B):
    K = ()
    for u in B:
        K = append(K, primitive(u))
    return K


@lru_cache(120000)
def ortho(K, d=6):
    piv = {lead(v): v for v in K}
    R = []
    for j in range(d):
        if j in piv:
            continue
        D = math.lcm(*(v[i] for i, v in piv.items()))
        R.append(
            primitive(
                [
                    D if l == j else (-piv[l][j] * (D // piv[l][l]) if l in piv else 0)
                    for l in range(d)
                ]
            )
        )
    return space(R)


def basis(terms, which, c=6):
    rows = set()
    for T in terms:
        V = T[which]
        mat = space(
            tuple(V.get((i, j), 0) for j in range(c)) for i in sorted({i for i, j in V})
        )
        rows.add(mat)
    lines = set()
    for A, B in combinations(rows, 2):
        K = space(ortho(A, c) + ortho(B, c))
        if len(K) == c - 1:
            lines.add(ortho(K, c)[0])
    return sorted(lines)


def vertices(terms):
    R = basis(terms, 2)
    T = basis(terms, 1)
    assert len(R) == len(T) == len(space(R)) == len(space(T)) == 6
    dual = sorted({ortho(space(B))[0] for B in combinations(R, 5)})
    U = dual + T
    ans = {}
    for subset in combinations(U, 5):
        L = space(subset)
        if len(L) == 5:
            v = ortho(L)[0]
            if v not in ans:
                ans[v] = tuple(
                    sum(not sum(a * b for a, b in zip(u, v)) for u in group)
                    for group in [dual, T]
                )
    return ans


def evaluate(H, M, prime=3, tangent=False):
    de.prime = prime
    cols = []
    for i in range(len(H[0])):
        col = {}
        for j, u in enumerate(M):
            part = {}
            for h, x in enumerate(u):
                if x:
                    de.add(part, x, H[h][i])
            col.update({(j, k): x for k, x in part.items()})
        cols.append(col)
    e = len(de.kernel(cols))
    if not tangent:
        return e
    piv, rels = de.eliminate(cols)
    # The point in the Grassmannian is parameterised by s*k free coordinates.
    free = [i for i in range(len(H)) if i not in map(lead, M)]
    deriv = []
    for t in free:
        z = []
        for rel in rels:
            part = {}
            for i, k in rel.items():
                de.subtract_mod(part, k, de.reduce_mod(H[t][i]))
            z.append(part)
        for j in range(len(M)):
            v = {}
            for l, part in enumerate(z):
                rem = de.quotient(piv, {(j, k): x for k, x in part.items()})
                v.update({(l, k): x for k, x in rem.items()})
            deriv.append(v)
    return e, len(rels), len(de.eliminate(deriv)[0])


def projected(ts, c):
    return [
        [
            {
                (i, k, r): x * y
                for (i, k), x in U.items()
                for (r, h), y in O.items()
                if h == j
            }
            for U, V, O in ts
        ]
        for j in range(c)
    ]


ROOT = Path(__file__).resolve().parent


def census(block, H):
    a, b, c = block["d"]
    de.prime = pr = block["prime"]
    num = len(block["terms"])
    counts = {}
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp) / "grass"
        subprocess.check_call(
            [
                "g++",
                "-O3",
                "-std=c++17",
                str(ROOT / "grass.cpp"),
                "-o",
                str(exe),
                "-DSIZE=" + str(num),
                "-DDIM=" + str(c),
                "-DBASE=" + str(num + 1),
                "-DPRIME=" + str(pr),
            ]
        )
        for line in (
            subprocess.check_output([exe], input=de.encode(H, a, b))
            .decode()
            .splitlines()
        ):
            if line.startswith("dist "):
                _, s, total, *hist = line.split()
                k = c - int(s)
                n = math.prod(pr**c - pr**j for j in range(k)) // math.prod(
                    pr**k - pr**j for j in range(k)
                )
                dist = dict(tuple(map(int, x.split("="))) for x in hist)
                assert int(total) == n == sum(dist.values())
                counts[k] = (max(dist), dist[max(dist)])
    assert len(counts) == c - 1
    return counts


def chart(B, pr):
    # Each row has a distinct pivot in this chart, and all pivots are units.
    assert all(v[lead(v)] % pr for v in B)
    return tuple(tuple((x * pow(v[lead(v)], -1, pr)) % pr for x in v) for v in B)


def special(ts, H, counts, pr):
    R = basis(ts, 2)
    T = basis(ts, 1)
    assert all(len(pf.factor(row[i])) == 3 for row in ts for i in [1, 2])
    points = vertices(ts)
    rays = sorted(z for z in points if evaluate(H, ortho((z,))) == 4)
    assert (
        len(points) == 122
        and len(rays) == 16
        and all(points[z] == (3, 3) for z in rays)
    )
    print("  Intersections", len(points), "exceptional", len(rays), flush=True)
    for k in range(1, 6):
        target, num = counts[k]
        P = {ortho(space(b)) for b in combinations(R, k)}
        Q = {space(b) for b in combinations(T, 6 - k)}
        ans = {b for b in P | Q if evaluate(H, b) == target}
        if k <= 3:
            generated = {
                ortho(L) for b in combinations(rays, k) if len(L := space(b)) == k
            }
            extra = {b for b in generated if evaluate(H, b) == target}
            assert len(extra) == (16, 120, 60)[k - 1]
            if k == 3:
                assert len(ans - extra) == 4 and (ans - extra) <= P
            ans |= extra
        if k == 4:
            generated = {
                ortho(L) for b in combinations(rays, k) if len(L := space(b)) == k
            }
            submax = max(evaluate(H, b) for b in generated)
            assert len(generated) == 440 and submax == 18
            print(
                "  Maximum among the 440 spans of four exceptional lines",
                submax,
                flush=True,
            )
        assert len(ans) == num and len({chart(h, pr) for h in ans}) == num
        for h in ans:
            assert evaluate(H, h, pr, True) == (target, target, k * (6 - k))
        print(
            "  k",
            k,
            "maximum",
            target,
            "rational maximisers",
            num,
            "full differential rank",
            k * (6 - k),
            flush=True,
        )


def main():
    if not __debug__:
        raise SystemExit("Run without -O")
    with gzip.open(ROOT / "blocks.json.gz", "rt") as f:
        blocks = json.load(f)
    for name, b in blocks.items():
        a, mid, c = b["d"]
        ts = pf.load(b)
        H = projected(ts, c)
        counts = census(b, H)
        print(
            name,
            "prime",
            b["prime"],
            "by kernel dimension",
            sorted(counts.items()),
            flush=True,
        )
        if name.startswith("3x3x6_40:"):
            special(ts, H, counts, b["prime"])
        else:
            for k, (m, _) in sorted(counts.items()):
                W = b["witness"][str(k)]
                assert len(W) == len(space(W)) == c - k and all(
                    len(row) == c for row in W
                )
                assert evaluate(H, W) == m
                print("  k", k, "attained over Q", m, flush=True)


if __name__ == "__main__":
    main()

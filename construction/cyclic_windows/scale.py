"""Balance the three factors of each rational rank-one term."""

import json
from fractions import Fraction as F
from math import lcm
from functools import lru_cache
from collections import Counter


@lru_cache(None)
def factors(n):
    k = 2
    ans = {}
    while k * k <= n:
        while n % k == 0:
            ans[k] = ans.get(k, 0) + 1
            n //= k
        k += 1
    if n != 1:
        ans[n] = 1
    return ans


@lru_cache(None)
def splits(d, c):
    out = [(1, 1, 1)]
    for p, a in factors(d).items():
        cap = factors(c)[p]
        out = [
            (v[0] * p**i, v[1] * p**j, v[2] * p ** (a - i - j))
            for v in out
            for i in range(cap + 1)
            for j in range(cap + 1)
            if 0 <= a - i - j <= cap
        ]
    return out


@lru_cache(None)
def denoms(q, D, prof):
    z = abs(q.numerator)
    # Choose the smallest peak, then minimize nonunits and fractions.
    best = None
    for ds in splits(q.denominator, D):
        for j in range(3) if z > 1 else (0,):
            top = max((prof[i][0] * (z if i == j else 1) * (D // ds[i]) for i in range(3)))
            key = top
            if best is not None and key > best[0]:
                continue
            u = sum(
                n
                for i, (_, a) in enumerate(prof)
                for x, n in a
                if x * (z if i == j else 1) != ds[i]
            )
            f = sum(
                n for i, (_, a) in enumerate(prof) for x, n in a if x * (z if i == j else 1) % ds[i]
            )
            if best is None or (top, u, f) < best[:3]:
                best = (top, u, f, ds, j)
    ds, j = best[-2:]
    return tuple(F(q.numerator if i == j else 1, ds[i]) for i in range(3))


def balance(rows, dims, *, choose=denoms):
    D0 = lcm(*(c.denominator for _, c, *_ in rows))
    D = 1
    for p, e in factors(D0).items():
        D *= p ** ((e + 2) // 3)
    ret = {"n": dims, "m": len(rows), "u": [], "v": [], "w": []}

    def profile(x):
        a = Counter(map(abs, x.values()))
        return max(a), tuple(sorted(a.items()))

    lut = {}
    for tag, c, *r in rows:
        t = choose(c, D, tuple(map(profile, r)))
        assert t[0] * t[1] * t[2] == c
        for j, v in enumerate(r):
            line = [0] * (dims[j] * dims[(j + 1) % 3])
            tv = t[j]
            if tv not in lut:
                lut[tv] = {}
            hh = lut[tv]
            for i, x in v.items():
                if x not in hh:
                    q = x * tv
                    hh[x] = int(q) if q.denominator == 1 else str(q)
                line[i] = hh[x]
            ret["uvw"[j]].append(line)
    return json.dumps(ret, separators=(",", ":")).encode(), D

"""Intersections of projective secants. All coordinates are integers."""

from collections import defaultdict, Counter
from itertools import combinations
from math import gcd


def pivot(v):
    return next(i for i, x in enumerate(v) if x)


def content(v):
    h = gcd(*v)
    return -h if h and v[pivot(v)] < 0 else h


def prim(v):
    h = content(v)
    return tuple(x // h for x in v)


def secants(pts):
    pts = list(dict.fromkeys(prim(v) for v in pts))
    if len(pts) < 4 or len(pts[0]) < 3:
        return Counter()
    seen = set(pts)
    count = Counter()
    for i, j in combinations(range(len(pts)), 2):
        u, v = pts[i], pts[j]
        p = pivot(u)
        q = next(l for l in range(len(u)) if u[p] * v[l] != u[l] * v[p])
        det = u[p] * v[q] - u[q] * v[p]
        buckets = defaultdict(list)
        for k, r in enumerate(pts):
            if k in (i, j):
                continue
            a = r[p] * v[q] - r[q] * v[p]
            b = u[p] * r[q] - u[q] * r[p]
            rem = [det * x - a * y - b * z for x, y, z in zip(r, u, v)]
            h = content(rem)
            if h:
                buckets[tuple(x // h for x in rem)].append((a, b, h))
            elif k < j:
                break
        else:
            found = set()
            for group in buckets.values():
                for (a, b, h), (d, e, t) in combinations(group, 2):
                    x, y = a * t - d * h, b * t - e * h
                    if x == 0 or y == 0:
                        continue
                    point = prim([x * r + y * s for r, s in zip(u, v)])
                    if point not in seen:
                        found.add(point)
            count.update(found)
    assert all(n > 1 for n in count.values())
    return count

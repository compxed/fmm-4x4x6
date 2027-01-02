"""Generate rational candidate directions using only the rows of the output factors."""

import itertools
from collections import Counter
import math
from directions import kernel, add, proof


def ray(row, c):
    den = math.lcm(*(x.denominator for x in row.values()))
    v = [int(row.get(i, 0) * den) for i in range(c)]
    common = math.gcd(*v) * (1 if next(u for u in v if u) > 0 else -1)
    return tuple(x // common for x in v)


def planes(ts, c):
    spaces = {}
    mult = Counter()
    for _, _, W in ts:
        f = proof.factor(W)
        if len(f) != 2:
            continue
        u, v = (h[1] for h in f)
        wedge = {
            (i, j): u.get(i, 0) * v.get(j, 0) - u.get(j, 0) * v.get(i, 0)
            for i, j in itertools.combinations(sorted(set(u) | set(v)), 2)
        }
        key = proof.line(proof.nz(wedge))
        spaces[key] = (u, v)
        mult[key] += 1
    points = {}
    for i, j in itertools.combinations(spaces, 2):
        u, v = spaces[i]
        rel = kernel([u, v, *spaces[j]])
        if not rel:
            continue
        assert len(rel) == 1
        z = {}
        add(z, rel[0].get(0, 0), u)
        add(z, rel[0].get(1, 0), v)
        points.setdefault(ray(z, c), set()).update((i, j))
    return len(spaces), {
        z: (len(s), sum(mult[k] for k in s)) for z, s in points.items()
    }

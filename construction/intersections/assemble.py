"""Reconstruct ordered matrix products from compatible layers sharing proportional forms."""

from collections import Counter, defaultdict
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from boundary_geometry import proof as pf


def audit(d, terms):
    a, b, c = d
    total = defaultdict(int)
    for X, Y, W in terms:
        assert X and Y and W
        for (i, j), x in X.items():
            for (l, k), y in Y.items():
                for (p, q), w in W.items():
                    total[i, j, l, k, p, q] += x * y * w
    for i in range(a):
        for j in range(b):
            for k in range(c):
                total[i, j, j, k, i, k] -= 1
    assert not any(total.values()), d


def align(stack):
    """Match normalized left forms and transfer the relative scale to the right."""
    reps, groups = {}, defaultdict(list)
    offset = 0
    for width, ts in stack:
        for X, Y, W in ts:
            key = pf.line(X)
            A = reps.setdefault(key, X)
            fac = pf.div(X[min(X)], A[min(X)])
            assert all(fac * v == X[i] for i, v in A.items())
            Z = {(j, k + offset): pf.num(fac * x) for (j, k), x in Y.items()}
            C = {(i, k + offset): x for (i, k), x in W.items()}
            groups[key].append((Z, C))
        offset += width
    return [(reps[k], g) for k, g in groups.items()]


def expand(a, b, u, t, stack, inside):
    """Use one column per occurrence, including repeats within a layer."""
    width = sum(s for s, ts in stack)
    dims = (u * a, t * b, width)
    out = []
    hist = Counter()
    for X, group in align(stack):
        d = len(group)
        hist[d] += 1
        L = {
            (p, h): {(p * a + i, h * b + j): x for (i, j), x in X.items()}
            for p in range(u)
            for h in range(t)
        }
        R = {
            (h, l): {(h * b + j, k): x for (j, k), x in Y.items()}
            for h in range(t)
            for l, (Y, W) in enumerate(group)
        }
        O = {
            (p, l): {(p * a + i, k): x for (i, k), x in W.items()}
            for p in range(u)
            for l, (Y, W) in enumerate(group)
        }
        for term in inside[d]:
            out.append(
                tuple(pf.apply(s, f) for s, f in zip(term, (L, R, O), strict=True))
            )
    return pf.permute(out, dims, sorted(dims)), dict(sorted(hist.items()))


def join(d, axis, j, left, right):
    out = []
    for part, size, shift in ((left, j, 0), (right, d[axis] - j, j)):
        dims = list(d)
        dims[axis] = size
        off = [shift * int(i == axis) for i in range(3)]
        for term in pf.permute(part, sorted(dims), dims):
            out.append(
                tuple(
                    {(x + off[r], y + off[s]): z for (x, y), z in row.items()}
                    for row, (r, s) in zip(term, ((0, 1), (1, 2), (0, 2)))
                )
            )
    return out

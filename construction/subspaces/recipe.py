"""Expand a common set of left forms over independently chosen column layers."""

from collections import defaultdict
import json
import lzma
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from boundary_geometry import proof as pf


def load():
    with lzma.open(HERE / "recipes.json.xz", "rt") as fp:
        db = json.load(fp)
    for item in db["recipes"].values():
        if "layers" in item:
            item["tails"] = []
            for name, count in item["layers"].items():
                layer = db["layers"][name]
                assert layer["outer"] == item["plan"]["outer"] and count > 0
                item["tails"].append(dict(layer, count=count))
    return db


def pattern(layer):
    return {
        i: ({(j, k): pf.num(x) for j, k, x in y}, {(j, k): pf.num(x) for j, k, x in z})
        for i, y, z in layer["forms"]
    }


def audit_layer(X, a, b, layer):
    p = pattern(layer)
    assert len(p) == len(layer["forms"])
    audit(X, a, b, layer["width"], p)


def audit(X, a, b, w, p):
    """Check all tensor coefficients of a layer using exact arithmetic."""
    vals = defaultdict(int)
    for i, (V, W) in p.items():
        assert 0 <= i < len(X) and V and W
        for (m, j), x in X[i].items():
            for (l, d), y in V.items():
                for (n, h), z in W.items():
                    vals[m, j, l, d, n, h] += x * y * z
    for m in range(a):
        for j in range(b):
            for d in range(w):
                vals[m, j, j, d, m, d] -= 1
    assert not any(vals.values())


def build(recipe, pool, check=True):
    r = recipe["plan"]
    a, b, c = pool[r["outer"]]["d"]
    outer = pf.load(pool[r["outer"]])
    X = [t[0] for t in outer]
    full = {i: t[1:] for i, t in enumerate(outer)}
    u, t = r["u"], r["t"]
    inner = {int(l): pf.load(pool[nm]) for l, nm in recipe["inside"].items()}
    for l, name in recipe["inside"].items():
        assert pool[name]["d"] == [u, t, int(l)]
    tails = recipe["tails"]
    if check:
        for layer in tails:
            audit_layer(X, a, b, layer)
    stack = [(c, full)] * r["v"] + [
        (e["width"], pattern(e)) for e in tails for _ in range(e["count"])
    ]
    width = sum(w for w, _ in stack)
    dims = (u * a, t * b, width)
    assert pf.fmt(dims) == r["fmt"]
    out = []
    for i, A in enumerate(X):
        van = []
        off = 0
        for size, YZ in stack:
            if i in YZ:
                van.append((off, *YZ[i]))
            off += size
        l = len(van)
        if not l:
            continue
        # Compress the active column layers to consecutive inner indices.
        L = {
            (r0, s0): {(r0 * a + j, s0 * b + k): x for (j, k), x in A.items()}
            for r0 in range(u)
            for s0 in range(t)
        }
        R = {
            (s0, h): {(s0 * b + j, offset + k): x for (j, k), x in B.items()}
            for s0 in range(t)
            for h, (offset, B, _) in enumerate(van)
        }
        O = {
            (r0, h): {(r0 * a + j, offset + k): x for (j, k), x in C.items()}
            for r0 in range(u)
            for h, (offset, _, C) in enumerate(van)
        }
        out.extend(
            tuple(
                {
                    coord: pf.num(y * x)
                    for ij, y in part.items()
                    for coord, x in forms[ij].items()
                }
                for part, forms in zip(trip, (L, R, O))
            )
            for trip in inner[l]
        )
    assert len(out) == r["pred"]
    return pf.permute(out, dims, sorted(dims))


def join(d, axis, j, left, right):
    """Place two lists of terms from sorted formats along one Cartesian axis."""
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

"""Replay a selected construction from the published blocks and verify its exact relations."""

import argparse
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
import csv
from fractions import Fraction as Q
from functools import lru_cache
import gzip
import hashlib
import itertools as it
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
if __package__:
    from . import factors as c
else:
    import factors as c

if not __debug__:
    raise RuntimeError("Run without -O so that the exact checks are active")


def records(file):
    with (HERE / file).open(encoding="utf-8") as f:
        return {r["format"]: r for r in csv.DictReader(f)}


def read(path):
    data = path.read_bytes()
    return gzip.decompress(data) if path.suffix == ".gz" else data


M = json.loads(read(HERE / "masks.json"))
PLANS = json.loads(read(HERE / "plans.json.gz"))
INPUTS = records("inputs.csv")
RESULTS = records("results.csv")


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def key(d):
    return "x".join(map(str, sorted(d)))


def dim(k):
    return tuple(map(int, k.split("x")))


def cnt(block):
    return len(block[1][0])


def parts(d, rule):
    u, *numbers = rule
    ps = list(map(int, numbers))
    if u in "abc":
        j = "abc".index(u)
        return [d[:j] + (v,) + d[j + 1 :] for v in [ps[0], d[j] - ps[0]]]
    if u == "K":
        return [tuple(ps), tuple(v // w for v, w in zip(d, ps))]
    if u == "S":
        m, x, y, z = ps
        sizes = list(it.product(*[(v, s - v) for s, v in zip(d, [x, y, z])]))
        return [sizes[i] for i in M[m]["blocks"]]
    raise ValueError(rule)


def compose(layout, dims, blocks):
    op, *params = layout
    if op in ("a", "b", "c"):
        return c.add(*blocks, "abc".index(op))
    if op == "K":
        return c.kron(*blocks)
    if op != "S":
        raise ValueError(layout)
    # Map each inner coordinate to the nonzero cells of its outer
    # Strassen factor. Discard coordinates outside the shorter half.
    mask, *widths = map(int, params)
    output = [[], [], []]
    sizes = [(x, y - x) for x, y in zip(widths, dims)]
    for factors, (local, rows) in zip(M[mask]["terms"], blocks, strict=True):
        for f, pattern in enumerate(factors):
            g = (f + 1) % 3
            # Mask W is listed by rows of the output, unlike the stored W.
            cells = [
                (i % 2, i // 2, v) if f == 2 else (i // 2, i % 2, v)
                for i, v in enumerate(pattern)
                if v
            ]
            images = []
            for pos in range(local[f] * local[g]):
                i, j = divmod(pos, local[g])
                images.append(
                    [
                        ((x * widths[f] + i) * dims[g] + y * widths[g] + j, v)
                        for x, y, v in cells
                        if i < sizes[f][x] and j < sizes[g][y]
                    ]
                )
            for row in rows[f]:
                output[f].append(
                    {q: c.prod(x, y) for p, x in row.items() for q, y in images[p]}
                )
    return dims, output


def dot(v, w):
    return sum(Q(x) * Q(w.get(i, 0)) for i, x in v.items())


def projrow(row, width, kw, pivot, changes):
    # Send a row through a sparse matrix specified by columns.
    z = defaultdict(int)
    for ix, x in row.items():
        i, j = divmod(ix, width) if kw == 0 else (ix % width, ix // width)
        if i != pivot:
            v = i - (i > pivot)
            pos = v * width + j if kw == 0 else j * (width - 1) + v
            if pos not in z:
                z[pos] = x
            else:
                z[pos] = c.clean(Q(z[pos]) + Q(x))
        for k, y in changes.get(i, ()):
            v = k - (k > pivot)
            pos = v * width + j if kw == 0 else j * (width - 1) + v
            z[pos] = c.clean(Q(z[pos]) + Q(x) * y)
    return {k: x for k, x in z.items() if x}


def project(block, p, q, pivot=None):
    # p annihilates the image of the right injection, q spans the kernel of the output map.
    (a, b, h), (U, V, W) = block
    v, w = dict(p), dict(q)
    alpha = dot(v, w)
    assert alpha
    pivot = min(v.keys() & w.keys()) if pivot is None else pivot
    F = {pivot: [(i, -Q(x) / Q(v[pivot])) for i, x in v.items() if i != pivot]}
    G = {
        i: [(j, -Q(x) * Q(y) / alpha) for j, y in w.items() if j != pivot]
        for i, x in v.items()
    }
    aV = [projrow(row, h, 1, pivot, F) for row in V]
    aW = [projrow(row, a, 0, pivot, G) for row in W]
    keep = [j for j in range(len(V)) if aV[j] and aW[j]]
    return (a, b, h - 1), [[r[i] for i in keep] for r in [U, aV, aW]]


def rearrange(block, tail):
    d, arr = block
    maps = []
    for dim0, v in zip(d, tail):
        ll = [i for i in range(dim0) if i not in v] + list(v)
        maps.append([ll.index(i) for i in range(dim0)])
    o = []
    for f, rows in enumerate(arr):
        j = (f + 1) % 3
        w = d[j]
        ind = [maps[f][i // w] * w + maps[j][i % w] for i in range(d[f] * w)]
        o.append([{ind[i]: v for i, v in row.items()} for row in rows])
    return d, o


def prove(U, V, w):
    """Require the weighted sum of the flattened tensor products to vanish over Q."""
    a = defaultdict(list)
    for i, x in w.items():
        for j, y in U[i].items():
            a[j].append((i, Q(x) * Q(y)))
    for terms in a.values():
        value = defaultdict(int)
        for i, q in terms:
            if q.denominator == 1:
                q = q.numerator
            for j, z in V[i].items():
                value[j] += q * (z if isinstance(z, int) else Q(z))
        assert not any(value.values()), "false relation"


def step(block, axis, rels):
    """Solve for each pivot in the pair, then update the third factor exactly."""
    d, rs = block
    U, V, W = [rs[(axis + h) % 3] for h in range(3)]
    W = [row.copy() for row in W]
    drop = {p for p, w in rels}
    for p, w in rels:
        assert w[p] == 1 and set(w) & drop == {p}
        prove(U, V, w)
        for i, x in w.items():
            if i == p:
                continue
            for j, z in W[p].items():
                y = Q(W[i].get(j, 0)) - Q(x) * Q(z)
                if y:
                    W[i][j] = c.clean(y)
                else:
                    W[i].pop(j, None)
    keep = [i for i in range(len(U)) if W[i] and i not in drop]
    out = list(rs)
    out[(axis + 2) % 3] = W
    return (d, [[row[i] for i in keep] for row in out])


@lru_cache(maxsize=10)
def source(k):
    item = INPUTS[k]
    raw = read(ROOT / item["path"])
    if sha(raw) != item["json_sha256"]:
        raise ValueError(f"input digest mismatch for {k}")
    block = c.decode(json.loads(raw))
    assert block[0] == dim(k) and cnt(block) == int(item["products"])
    return block


def build(k, optimized):
    rule = PLANS["optimized"].get(k) if optimized else None
    if not rule:
        layout = PLANS["basic"].get(k)
        if layout is None:
            return source(k)
        rule = {"kind": "compose", "layout": layout}
        optimized = False
    proof = rule.get("proof", {})
    if rule["kind"] == "projection":
        parent = source(proof["parent"])
        assert cnt(parent) == proof["base"]
        block = project(parent, proof["v"], proof["w"])
        assert (
            sha(c.dense(block)) == proof["sha_pre"] and cnt(block) == proof["nonzero"]
        )
    else:
        layout = rule["layout"]
        dims = parts(dim(k), layout)
        blocks = {d: c.orient(build(key(d), optimized), d) for d in set(dims)}
        if rule["kind"] == "aligned":
            blocks[dims[0]] = rearrange(blocks[dims[0]], proof["tail"])
        block = compose(layout, dim(k), [blocks[d] for d in dims])
        if rule["kind"] == "aligned":
            assert cnt(block) == proof["before"]
            keep = [i for i, t in enumerate(zip(*block[1])) if all(t)]
            block = block[0], [[r[i] for i in keep] for r in block[1]]
            assert cnt(block) == proof["rank"]
    for s in proof.get("steps", []):
        assert cnt(block) == s["before"]
        deps = [
            (p, {int(i): v for i, v in terms.items()}) for p, terms in s["relations"]
        ]
        assert s["before"] - s["ranks"][s["axis"]] == len(deps)
        block = step(block, s["axis"], deps)
        assert cnt(block) == s["after"]
    assert block[0] == dim(k)
    return block


def reconstruct(k):
    dims, rows = build(k, k in PLANS["optimized"])
    if k in PLANS["rescale"]:
        rows = [list(r) for r in rows]
        for t, factors in PLANS["rescale"][k].items():
            assert len(factors) == 3 and math.prod(map(Q, factors)) == 1
            for factor, f in zip(rows, factors):
                factor[int(t)] = {
                    i: c.clean(Q(x) * Q(f)) for i, x in factor[int(t)].items()
                }
    assert len(rows[0]) == int(RESULTS[k]["products"])
    raw = c.dense((dims, rows))
    if sha(raw) != RESULTS[k]["json_sha256"]:
        raise ArithmeticError(f"reconstruction mismatch for {k}")
    return raw


def check(k):
    if reconstruct(k) != read(ROOT / RESULTS[k]["json"]):
        raise ValueError(f"coefficient file mismatch for {k}")
    return k


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--jobs", type=int, default=1)
    parser.add_argument("formats", nargs="*")
    args = parser.parse_args()
    if args.all == bool(args.formats) or args.jobs < 1:
        parser.error("choose --all or one or more formats and a positive job count")
    names = list(RESULTS) if args.all else [s.replace("×", "x") for s in args.formats]
    if set(names) - RESULTS.keys():
        parser.error(f"unknown formats {sorted(set(names) - RESULTS.keys())}")
    with ProcessPoolExecutor(args.jobs) as pool:
        for k in pool.map(check, names):
            print(k, RESULTS[k]["products"], "OK", flush=True)
    print(len(names), "schemes reproduced")


if __name__ == "__main__":
    main()

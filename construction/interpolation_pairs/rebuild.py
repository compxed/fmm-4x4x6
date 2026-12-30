"""Reproduce the aligned block schemes and check their exact coefficient rows."""
import argparse
import csv
import hashlib
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path[:0] = [str(ROOT), str(HERE.parent)]
from construction.coordinates.cuts.rebuild import perform, transform
from construction.grid_variants import rebuild as grid
from construction.interpolation import parent
from construction.interpolation_pairs import blocks
from construction.interpolation_pairs.scale import balance
from construction.pair_reductions.rebuild import eliminate


def interpolated(args):
    p = parent(*args)
    return [(grid.sparse(u, p.k), grid.sparse(v, p.n), grid.sparse(w, p.n))
            for u, v, w in p.terms]


def same_terms(left, right):
    """Allow a redistribution of scale within each simple tensor."""
    for term, other in zip(left, right, strict=True):
        weight = 1
        for a, b in zip(term, other, strict=True):
            assert a and a.keys() == b.keys()
            i = next(iter(a))
            ratio = Fraction(a[i], b[i])
            assert all(x == ratio * b[k] for k, x in a.items())
            weight *= ratio
        assert weight == 1


def read_block(item):
    dst = tuple(item["dims"])
    if "build" in item:
        dims, terms = blocks.build(item["build"])
    elif "seed" in item:
        dims = grid.shape(item["seed"])
        # These shears act on the original seed before permutation.
        terms = perform(blocks.seed(dims), item["changes"])
        return grid.permute(terms, dims, dst)
    else:
        dims, terms = grid.unjson(ROOT / item["path"])
    return perform(grid.permute(terms, dims, dst), item.get("changes", []))


def embed(terms, dims, halves, placement):
    """Place one inner product in the four quadrants of each factor and crop."""
    def place(row, h):
        u, v = grid.AX[h]
        x, y = halves[u], halves[v]
        result = {}
        for pos, sign in enumerate(placement[h]):
            if not sign:
                continue
            a, b = divmod(pos, 2)
            stop_i = dims[u] - x if a else x
            stop_j = dims[v] - y if b else y
            for (i, j), val in row.items():
                if i < stop_i and j < stop_j:
                    result[i + a*x, j + b*y] = sign * val
        return result

    return [tuple(place(r, h) for h, r in enumerate(t)) for t in terms]


def reduce_pair(rec):
    inner, t = grid.unjson(ROOT / rec["block"])
    assert inner == tuple(rec["inner"])
    if rec.get("parent") == [1, 1, 2]:
        head = blocks.reorder(interpolated(rec["parent"]), rec["axes"])
        small, tail = grid.unjson(ROOT / rec["kron_with"])
        assert small == (4, 4, 4) and len(tail) == 48
        assert grid.kron(head, tail, small) == t
    elif rec.get("parent") == [1, 2, 3]:
        same_terms(interpolated(rec["parent"]), t)
    for axis, matrices in enumerate(rec["maps"]):
        a, b = [[[grid.Q(x) for x in row] for row in m] for m in matrices]
        assert len(a) == len(b) == inner[axis]
        assert all(len(row) == inner[axis] for row in a + b)
        assert all(grid.dot(p, q) == int(i == j)
                   for i, p in enumerate(a) for j, q in enumerate(b))
        t = transform(t, axis, a, b)
    x, y = [embed(t, rec["ordered_target"], rec["H"], row) for row in rec["grid"][5:]]
    matches = [i for i, (l, r) in enumerate(zip(x, y)) if l[1:] == r[1:]]
    assert len(matches) == rec["overlap"]
    if rec["target"] in ([14, 22, 22], [16, 22, 22]):
        assert matches == [48*i+j for i in (0, 1, 3, 4, 6, 7) for j in (0, 20, 25, 41)]
    assert [i for i, term in enumerate(x+y) if not all(term)] == rec["zeros"]
    z = [term for term in x+y if all(term)]
    for step in rec["joint"]:
        assert len(z) == step["old"]
        z = eliminate(z, step)
        assert len(z) == step["new"]
    return z, len(x) + len(y)


def reconstruct(rec):
    dims = tuple(rec["target"])
    pieces = rec["pieces"]
    if rec["op"] == "+":
        a, b = pieces
        axis = rec["axis"]
        out = read_block(a) + grid.shift(read_block(b), axis, a["dims"][axis])
        assert len(out) == rec["before"]
    else:
        dst = tuple(rec["ordered_target"])
        assert len(pieces) == (5 if rec["op"] == "pair" else 7)
        out = [term for item, placement in zip(pieces, rec["grid"])
               for term in embed(read_block(item), dst, rec["H"], placement)]
        if rec["op"] == "pair":
            reduced, raw = reduce_pair(rec)
            assert len(out) + raw == rec["before"]
            out.extend(reduced)
        else:
            assert rec["op"] == "s" and len(out) == rec["before"]
        out = grid.permute(out, dst, dims)
    assert len(out) == rec["products"]
    return balance(out, rec.get("minimum_scale", rec["denominator"]))


def check(name):
    rec = json.loads((HERE / "recipes" / (name + ".json")).read_bytes())
    dims = grid.shape(name)
    assert dims == tuple(rec["target"])
    rows = reconstruct(rec)
    if "alternative" in rec:
        assert (dims, rows) == grid.unjson(ROOT / rec["alternative"])
        rows = balance(rows, rec["denominator"], minimum=False)
    assert (dims, rows) == grid.unjson(ROOT / rec["file"]), name
    return f"{name} {len(rows)} OK"


def main():
    if not __debug__:
        raise SystemExit("Run without -O to enable all consistency checks")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("formats", nargs="*", help="e.g. 14x22x22 17x23x26")
    parser.add_argument("--jobs", type=int, default=1)
    args = parser.parse_args()
    with (HERE / "inputs.csv").open(newline="", encoding="utf-8") as src:
        for r in csv.DictReader(src):
            if hashlib.sha256((ROOT / r["path"]).read_bytes()).hexdigest() != r["sha256"]:
                raise ValueError(f"Changed input {r['path']}")
    with (HERE / "results.csv").open(newline="") as src:
        names = [row["format"] for row in csv.DictReader(src)]
    if not set(args.formats) <= set(names):
        parser.error("Unknown format")
    with ProcessPoolExecutor(args.jobs) as pool:
        for result in pool.map(check, args.formats or names):
            print(result, flush=True)


if __name__ == "__main__":
    main()

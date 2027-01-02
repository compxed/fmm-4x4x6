"""Reconstruct selected schemes, including the block sums, without the coefficient archive."""

import csv, gzip, hashlib, json, lzma, sys
from pathlib import Path
from collections import Counter
from assemble import pf
import assemble

ROOT = Path(__file__).resolve().parent


def book():
    with lzma.open(ROOT / "recipes.json.xz", "rt") as src:
        return json.load(src)


def profiles(stack):
    rows = [Counter(pf.line(x) for x, _, _ in terms) for s, terms in stack]
    return [frozenset(row.items()) for row in rows]


def main():
    if not __debug__:
        raise SystemExit("Run without -O")
    db = book()
    with open(ROOT / "results.csv") as src:
        rows = {r["format"]: r for r in csv.DictReader(src)}
    with open(ROOT / "plans.csv") as src:
        details = {r["format"]: r for r in csv.DictReader(src)}
    blocks = db["pool"]
    plans = db["recipes"]
    assert plans.keys() == rows.keys() == details.keys()

    def make(key):
        if key in blocks:
            return pf.load(blocks[key])
        r = plans[key]
        row = details[key]
        assert row["products"] == rows[key]["products"]
        dims = pf.tup(key)
        if "parts" in r:
            assert row["kind"] == "sum"
            axis, cut = r["axis"], r["cut"]
            assert (axis, cut) == (int(row["axis"]), int(row["cut"]))
            assert " + ".join(label.removeprefix("inner_") for label in r["parts"]) == row["source"]
            assert 0 < cut < dims[axis]
            for label, size in zip(r["parts"], [cut, dims[axis] - cut], strict=True):
                part = pf.fmt(blocks[label]["d"]) if label in blocks else label
                assert pf.fmt(dims[:axis] + (size,) + dims[axis + 1 :]) == part
            ts = assemble.join(dims, axis, cut, *(make(t) for t in r["parts"]))
        else:
            assert row["kind"] == "layers"
            a, b, _ = blocks[r["layers"][0]]["d"]
            u, t = r["u"], r["t"]
            stack = []
            for l in r["layers"]:
                x = blocks[l]
                assert x["d"][:2] == [a, b]
                stack.append((x["d"][2], pf.load(x)))
            assert len(set(profiles(stack))) == int(row["distinct_profiles"])
            assert len(set(s for s, _ in stack)) == int(row["distinct_widths"])
            assert (u, t) == (int(row["u"]), int(row["t"]))
            assert "+".join(str(s) for s, _ in stack) == row["widths"]
            w = sum(s for s, _ in stack)
            assert pf.fmt([u * a, t * b, w]) == key
            inner = {}
            for j, label in r["inside"].items():
                assert blocks[label]["d"] == [u, t, int(j)]
                inner[int(j)] = pf.load(blocks[label])
            ts, counts = assemble.expand(a, b, u, t, stack, inner)
            assert (
                " + ".join(f"{n}*{len(inner[k])}" for k, n in counts.items())
                == row["profile"]
            )
        assert len(ts) == int(row["products"])
        return ts

    for name in sys.argv[1:] or rows:
        data = pf.dense(pf.tup(name), make(name))
        assert hashlib.sha256(data).hexdigest() == rows[name]["json_sha256"], name
        published = ROOT.parents[1] / rows[name]["json"]
        assert gzip.decompress(published.read_bytes()) == data, name
        print(name, rows[name]["products"], "OK", flush=True)


if __name__ == "__main__":
    main()

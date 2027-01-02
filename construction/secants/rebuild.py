"""Expand all unequal layers and certify every pair relation over Q."""

from pathlib import Path
from directions import proof as pf
import gzip, json, hashlib, csv
from check_scan import loss
from directions import kernel

ROOT = Path(__file__).resolve().parent


def assemble(r, I, maps):
    p0, d, q = I["outer"]["d"]
    u, t, v = I["short"]["d"]
    big = pf.load(I["long"])
    small = pf.load(I["short"])
    P, Q, N, M = [[[pf.num(z) for z in row] for row in mat] for mat in maps]
    pf.invcheck(P, Q)
    pf.invcheck(N, M)
    big = [(X, pf.trans(Y, 1, N), pf.trans(W, 1, M)) for X, Y, W in big]

    def layers(m, g):
        eye = [[int(j == i) for j in range(g)] for i in range(g)]
        return [(eye, eye, g * j) for j in range(m)]

    left = layers(u, p0)
    right = layers(v, q)
    rem = (P, Q, v * q)
    ts = []
    count = 0
    for X, Y, W in pf.load(I["outer"]):
        extra = bool(pf.trans(Y, 1, P) and pf.trans(W, 1, Q))
        count += extra
        F = [
            (
                {(i, j + d * k): x for (i, j), x in X.items()},
                {(j + d * k, i): x for (j, i), x in Y.items()},
            )
            for k in range(t)
        ]
        rules = pf.layerforms(left, right + [rem] if extra else right, F, W)
        for tri in big if extra else small:
            term = tuple(pf.apply(s, f) for s, f in zip(tri, rules))
            if all(term):
                ts.append(term)
    assert count == r["h"] and len(ts) == r["cost"]
    dims = [p0 * u, d * t, v * q + len(P)]
    assert pf.fmt(dims) == r["fmt"]
    return pf.permute(ts, dims, sorted(dims))


def validate(r, I, maps):
    ts = pf.load(I["long"])
    z = r["z"]
    assert loss(ts, z) == r["e"]
    P, Q, N, M = [[[pf.num(z) for z in row] for row in mat] for mat in maps]
    assert all(not sum(a * b for a, b in zip(row, z)) for row in M[:-1])
    cols = []
    for X, Y, W in pf.load(I["outer"]):
        W2 = pf.trans(W, 1, Q)
        if W2 and pf.trans(Y, 1, P):
            cols.append({(k, j): x * y for k, x in X.items() for j, y in W2.items()})
    assert len(cols) == r["h"] and len(kernel(cols)) == r["h"] - r["rho"]
    assert r["cost"] - (r["h"] - r["rho"]) * r["e"] == r["pred"]


def main():
    if not __debug__:
        raise SystemExit("Run without -O")
    with gzip.open(ROOT / "recipes.json.gz", "rt") as f:
        plans = json.load(f)
    with (ROOT / "reductions.csv").open() as fp:
        reductions = {row["format"]: row for row in csv.DictReader(fp)}
    for row in csv.DictReader(open(ROOT / "results.csv")):
        obj = plans.pop(row["format"])
        r = obj["plan"]
        I = obj["blocks"]
        summary = reductions.pop(row["format"])
        assert r["fmt"] == row["format"] and r["z"] == list(map(int, summary["z"].split()))
        assert r["outer"] == summary["outer"] and r["inner"] == summary["long"]
        assert (r["cost"], r["pred"]) == (int(summary["before_expansion"]), int(summary["bound_by_pairs"]))
        assert sum(len(s) for _, s in obj["eliminations"]) == int(summary["pair_pivots"])
        validate(r, I, obj["maps"])
        ts = assemble(r, I, obj["maps"])
        out = pf.reduce_terms(ts, obj["eliminations"])
        assert len(out) == int(row["products"])
        data = pf.dense(pf.tup(r["fmt"]), out)
        assert hashlib.sha256(data).hexdigest() == row["json_sha256"]
        assert data == gzip.decompress((ROOT.parents[1] / row["json"]).read_bytes())
        print(r["fmt"], len(ts), len(out), "OK", flush=True)
    assert not plans and not reductions


if __name__ == "__main__":
    main()

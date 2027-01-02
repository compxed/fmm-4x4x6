"""Verify the projections that turn the 40-term block into compatible 36- and 31-term tails."""

from pathlib import Path
import json
from geometry import evaluate, projected
from recipe import pattern, audit_layer, load, pf
from secants.directions import kernel, add

ROOT = Path(__file__).resolve().parent


def reduce(X, F, axis, by_size):
    order = sorted(F)
    if by_size:
        order.sort(key=lambda i: len(X[i]) * len(F[i][axis]))
    cols = [
        {(j, k): x * y for j, x in X[u].items() for k, y in F[u][axis].items()}
        for u in order
    ]
    deps = kernel(cols)
    out = {i: list(r) for i, r in F.items()}
    for rel in deps:
        pivot = max(rel)
        assert rel[pivot] == 1
        j = order[pivot]
        for z, x in rel.items():
            if z == pivot:
                continue
            k = order[z]
            D = out[k][1 - axis].copy()
            add(D, -x, F[j][1 - axis])
            out[k][1 - axis] = pf.nz(D)
        del out[j]
    return len(deps), {i: tuple(t) for i, t in out.items() if all(t)}


def main():
    if not __debug__:
        raise SystemExit("Run without -O")
    db = load()
    with open(ROOT / "projections.json") as f:
        choices = json.load(f)
    q = "3x3x6_40:012"
    ts = pf.load(db["pool"][q])
    X = [t[0] for t in ts]
    for key, m in choices.items():
        s = int(key)
        P, Q = [[[pf.num(z) for z in row] for row in m[t]] for t in ["P", "Q"]]
        pf.invcheck(P, Q)
        F = {
            i: (pf.trans(y, 1, P), pf.trans(w, 1, Q)) for i, (_, y, w) in enumerate(ts)
        }
        assert all(all(row) for row in F.values())
        eW = evaluate(projected(ts, 6), Q)
        eV = evaluate(projected([(x, w, y) for x, y, w in ts], 6), P)
        assert eV == eW == 4 * (6 - s)
        axis = m["axis"]
        loss, F = reduce(X, F, axis, True)
        # At width four the corrections also annihilate one output.
        vanished = len(ts) - loss - len(F)
        assert loss == eW and vanished == int(s == 4)
        count = 0
        for r in db["recipes"].values():
            if r["plan"].get("outer") != q:
                continue
            for z in r["tails"]:
                if z["width"] != s:
                    continue
                audit_layer(X, 3, 3, z)
                assert pattern(z) == F
                count += 1
        assert count
        print("Width", s, "nullities", eV, eW, "active", len(F), "formats", count)


if __name__ == "__main__":
    main()

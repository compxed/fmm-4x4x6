"""Build a parametric formula for every direct construction from its layer incidences.

python3 profiles.py > profiles.csv
python3 profiles.py 9x14x24 8x16x25
"""

import csv
import sys
from collections import Counter
from assemble import pf
from rebuild import ROOT, book


def main():
    if not __debug__:
        raise SystemExit("Run without -O")
    db = book()
    pool = db["pool"]
    with open(ROOT / "plans.csv") as f:
        rows = {r["format"]: r for r in csv.DictReader(f) if r["kind"] == "layers"}
    w = csv.writer(sys.stdout, lineterminator="\n")
    w.writerow(["format", "a", "b", "u", "t", "widths", "copies", "layer_keys",
                "multiplicity_vectors", "width_formula", "cost_formula"])
    for name in sys.argv[1:] or rows:
        rec, row = db["recipes"][name], rows[name]
        types = Counter(rec["layers"])
        mask = []
        widths = []
        a, b = pool[next(iter(types))]["d"][:2]
        for k in types:
            assert pool[k]["d"][:2] == [a, b]
            widths.append(pool[k]["d"][2])
            mask.append(Counter(pf.line(X) for X, _, _ in pf.load(pool[k])))
        h = Counter(tuple(m[g] for m in mask) for g in set().union(*mask))
        assert len(types) == int(row["distinct_profiles"]) == len(set(frozenset(v.items()) for v in mask))
        counts = list(types.values())

        def dot(v):
            return sum(c * m for c, m in zip(counts, v, strict=True))

        def form(v):
            return "+".join((str(t) + "*" if t > 1 else "") + "k" + str(j)
                            for j, t in enumerate(v, start=1) if t)

        u, t = rec["u"], rec["t"]
        assert pf.fmt((u * a, t * b, dot(widths))) == name
        price = {int(d): len(pool[k]["terms"]) for d, k in rec["inside"].items()}
        assert sum(n * price[dot(v)] for v, n in h.items()) == int(row["products"])
        expr = " + ".join(f"{n}*F({form(v)})" for v, n in sorted(h.items()))
        encoded = " ".join(f"{n}*(" + ",".join(map(str, v)) + ")" for v, n in sorted(h.items()))
        w.writerow([name, a, b, u, t, " ".join(map(str, widths)), " ".join(map(str, counts)),
                    " ".join(types), encoded, form(widths), expr])


if __name__ == "__main__":
    main()

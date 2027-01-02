"""Compare using one profile per width with mixing equal-cost profiles.
Run in this directory with python3 repeated.py > repeated.csv.
"""

from collections import Counter
import csv
from itertools import combinations_with_replacement, product
import json
import lzma
import math
import sys

import assemble
from assemble import pf
from rebuild import ROOT, book


def main():
    if not __debug__:
        raise SystemExit("Run without -O")
    data = book()
    pool = data["pool"]
    for file in ("overlaps", "repeat"):
        with lzma.open(ROOT / (file + ".json.xz"), "rt") as src:
            extra = json.load(src)
        assert not pool.keys() & extra["pool"].keys()
        pool.update(extra["pool"])
    with open(ROOT / "three_or_more.csv") as f:
        rows = {r["format"]: r for r in csv.DictReader(f) if r["distinct_widths"] == "2"}
    assert rows.keys() == extra["controls"].keys()
    checked = {}

    def block(k):
        if k not in checked:
            raw = pool[k]
            terms = pf.load(raw)
            assemble.audit(raw["d"], terms)
            checked[k] = Counter(pf.line(X) for X, _, _ in terms)
        return checked[k]

    w = csv.writer(sys.stdout, lineterminator="\n")
    w.writerow(["format", "widths", "choices_wide", "choices_narrow",
                "combinations", "one_per_width", "mixed_allowed",
                "gain_from_mixing", "min_profiles_at_best"])
    for name, cfg in extra["controls"].items():
        u, t = cfg["u"], cfg["t"]
        specs = cfg["options"]
        assert len(specs) == 2
        keys = [k for spec in specs for k in spec["keys"]]
        directions = dict.fromkeys(x for k in keys for x in block(k))
        table = {k: tuple(block(k)[x] for x in directions) for k in keys}
        assert len(set(table.values())) == len(keys)
        a, b, _ = pool[keys[0]]["d"]
        widths, choices = [], []
        count = 1
        for spec in specs:
            options, size = spec["keys"], spec["k"]
            s = pool[options[0]]["d"][2]
            assert all(pool[k]["d"] == [a, b, s] for k in options)
            assert len({sum(table[k]) for k in options}) == 1
            widths.extend([s] * size)
            count *= math.comb(len(options) + size - 1, size)
            choices.append(combinations_with_replacement(options, size))
        row = rows[name]
        assert pf.fmt((u * a, t * b, sum(widths))) == name
        assert "+".join(map(str, widths)) == row["widths"]
        price = {0: 0}
        for d, key in cfg["inner"].items():
            assert pool[key]["d"] == [u, t, int(d)]
            price[int(d)] = sum(block(key).values())

        def cost(seq):
            return sum(price[sum(z)] for z in zip(*(table[k] for k in seq), strict=True))

        best = {}
        tested = 0
        for wide, short in product(*choices):
            seq = wide + short
            n = len(set(seq))
            val = cost(seq)
            best[n] = min(val, best.get(n, val))
            tested += 1
        assert tested == count
        mixed, nbest = min((value, n) for n, value in best.items())
        actual = data["recipes"][name]["layers"]
        assert Counter(pool[k]["d"][2] for k in actual) == Counter(widths)
        assert mixed == int(row["products"]) == cost(actual), (name, mixed, row["products"])
        w.writerow([name, row["widths"], *(len(s["keys"]) for s in specs),
                    tested, best[2], mixed, best[2] - mixed, nbest])
        sys.stdout.flush()


if __name__ == "__main__":
    main()

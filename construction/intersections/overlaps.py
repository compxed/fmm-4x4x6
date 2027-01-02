"""Exhaustive search within the three finite libraries specified in overlaps.json.xz."""

import itertools, json, lzma, math
from collections import Counter
from assemble import pf
import assemble
from rebuild import ROOT, book


def main():
    if not __debug__:
        raise SystemExit("Run without -O")
    db = book()
    with lzma.open(ROOT / "overlaps.json.xz", "rt") as src:
        extra = json.load(src)
    assert not db["pool"].keys() & extra["pool"].keys()
    pool = db["pool"] | extra["pool"]
    checked = set()

    def block(k):
        r = pool[k]
        terms = pf.load(r)
        if k not in checked:
            assemble.audit(r["d"], terms)
            checked.add(k)
        return terms

    for name, p in extra["controls"].items():
        h0 = p["full"]
        a, b, c = pool[h0]["d"]
        u, t, k = p["u"], p["t"], p["k"]
        width = pool[p["keys"][0]]["d"][2]
        assert name == pf.fmt((u * a, t * b, c + k * width))
        full = Counter(pf.line(X) for X, _, _ in block(h0))
        choices = []
        for key in p["keys"]:
            assert pool[key]["d"] == [a, b, width]
            prof = Counter(pf.line(X) for X, _, _ in block(key))
            assert prof.keys() <= full.keys()
            choices.append(tuple(prof[g] for g in full))
        assert len(set(choices)) == len(choices)
        prices = {}
        for d, key in p["inner"].items():
            assert pool[key]["d"] == [u, t, int(d)]
            prices[int(d)] = len(block(key))
        best = {}
        tested = 0
        for seq in itertools.combinations_with_replacement(range(len(choices)), k):
            tot = sum(
                prices[sum(z)]
                for z in zip(full.values(), *(choices[i] for i in seq), strict=True)
            )
            r = len(set(seq))
            tested += 1
            if r not in best or tot < best[r][0]:
                best[r] = (tot, seq)
        assert tested == math.comb(k + len(choices) - 1, k)
        assert [best[i][0] for i in range(1, k + 1)] == p["expected"]
        selected = db["recipes"][name]["layers"]
        assert selected[0] == h0 and set(selected[1:]) <= set(p["keys"])
        assert len(set(selected[1:])) == k
        chosen = [choices[p["keys"].index(i)] for i in selected[1:]]
        assert (
            sum(prices[sum(v)] for v in zip(full.values(), *chosen, strict=True))
            == best[k][0]
        )
        print(
            name,
            "short layers",
            len(choices),
            "multisets",
            tested,
            "best by number of different short layers",
            best,
            flush=True,
        )


if __name__ == "__main__":
    main()

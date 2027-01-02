"""Verify the finite identities behind the family bounds and solve the allocation problem."""

from collections import Counter
from rebuild import book
from assemble import pf
import assemble


def allocations(F, w, r):
    # At most r different short patterns. Zero copies of a pattern are allowed.
    best = (10**30, None)
    for v in range(w // 4 + 1):
        if (w - 4 * v) % 3:
            continue
        k = (w - 4 * v) // 3
        dp = [(0, ())] + [(10**30, ())] * k
        for _ in range(r):
            dp = [
                min(
                    (dp[i - j][0] + F[v + k - j], dp[i - j][1] + (j,))
                    for j in range(i + 1)
                )
                for i in range(k + 1)
            ]
        cost = 4 * F[2 * v + k] + (12 - r) * F[v + k] + dp[k][0]
        best = min(best, (cost, (v, dp[k][1])))
    return best


def main():
    if not __debug__:
        raise SystemExit("Run without -O")
    db = book()
    pool = db["pool"]
    for k, b in pool.items():
        assemble.audit(b["d"], pf.load(b))
    print("Exact block identities", len(pool), flush=True)

    def patterns(family):
        return [
            (pool[k]["d"][2], Counter(pf.line(X) for X, _, _ in pf.load(pool[k])))
            for k in db["families"][family]
        ]

    full, *parts = patterns("four")
    assert full[0] == 4 and Counter(full[1].values()) == {1: 12, 2: 4}
    single = {l for l, m in full[1].items() if m == 1}
    missing = set()
    for s, mask in parts:
        assert s == 3 and len(mask) == 15 and set(mask.values()) == {1}
        assert mask.keys() <= full[1].keys()
        (absent,) = full[1].keys() - mask.keys()
        assert absent in single
        missing.add(absent)
    assert len(missing) == 4
    for u, t, w, expected in [
        (2, 4, 22, [707, 706, 705, 705]),
        (14, 6, 25, [6911, 6897, 6883, 6883]),
        (2, 5, 26, [1021, 1020, 1020, 1020]),
        (4, 3, 25, [1124, 1123, 1123, 1121]),
    ]:
        # Fix the prices to the chosen inner blocks, including the classical width-one case.
        F = {
            0: 0,
            **{
                b["d"][2]: len(b["terms"])
                for key, b in pool.items()
                if key.startswith("inner_") and b["d"][:2] == [u, t]
            },
        }
        results = [allocations(F, w, r) for r in range(1, 5)]
        assert all(
            cost == e
            for (cost, plan), e in zip(results, expected, strict=True)
        )
        print("Allocation", pf.fmt((u * 2, t * 3, w)), results, flush=True)
    # The two short layers in the width-14 family have disjoint omissions.
    layers = db["recipes"]["14x16x21"]["layers"]
    assert [pool[k]["d"] for k in layers] == [[3, 4, 8], [3, 4, 3], [3, 4, 3]]
    masks = [Counter(pf.line(x) for x, _, _ in pf.load(pool[k])) for k in layers]
    directions = set().union(*masks)
    joint = Counter(tuple(m[x] for m in masks) for x in directions)
    assert joint == {(2, 0, 1): 3, (2, 1, 0): 3, (2, 1, 1): 9,
                     (3, 1, 1): 11, (3, 1, 2): 2, (3, 2, 1): 2}
    for h in (4, 5):
        seq = patterns("chain" + str(h))
        assert [x for x, v in seq] == [6, h, 3, 2, 1]
        assert [len(v) for x, v in seq] == [40, 31 if h == 4 else 36, 24, 17, 9]
        assert all(set(v.values()) == {1} for x, v in seq)
        assert all(i.keys() > j.keys() for (x, i), (y, j) in zip(seq, seq[1:]))
        print("Strictly nested supports", [(x, len(v)) for x, v in seq], flush=True)
        if h == 4:
            for copies, width, expected in [([4, 0, 1, 1, 0], 29, 1396), ([4, 1, 1, 0, 0], 31, 1473)]:
                assert sum(n * s for n, (s, _) in zip(copies, seq, strict=True)) == width
                degrees = [sum(n * z[x] for n, (_, z) in zip(copies, seq, strict=True))
                           for x in seq[0][1]]
                assert sum(len(pool[f"inner_3x3x{d}"]["terms"]) for d in degrees) == expected


if __name__ == "__main__":
    main()

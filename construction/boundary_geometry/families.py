"""Specialise the bounds for arbitrary layer counts or regenerate families.csv."""

import csv
import json
import sys
from collections import Counter

import proof
from rebuild import archive


def eye(d):
    I = [[int(i == j) for j in range(d)] for i in range(d)]
    return [I, I]


def parameters(plan, outer):
    full, residual, last = [], [], []
    for side, d in zip(("left", "middle", "right"), outer["d"]):
        layers = plan[side]
        rem = len(layers[-1][0]) % d
        n = len(layers) - bool(rem)
        assert all(m == eye(d) for m in layers[:n])
        full.append(n)
        residual.append(rem)
        last.append(layers[n:])
    return full, residual, last


def profile(plan, outer):
    full, rem, tails = parameters(plan, outer)
    # One complete layer on each side keeps every group visible.
    test = {"shape": [d + r for d, r in zip(outer["d"], rem)]}
    for side, d, last in zip(("left", "middle", "right"), outer["d"], tails):
        test[side] = [eye(d)] + last
    sizes = Counter()
    for (a, b, c), _, _, factors, _ in proof.grouped(test, outer):
        first = sum(all(j < outer["d"][1] for i, j in u) for u, _ in factors)
        sizes[(a - 1, first, b - first, c - 1)] += 1
    return full, rem, sizes


def children(sizes, u, t, v):
    result = Counter()
    for (x, p, y, z), mult in sizes.items():
        d = (u + x, t * p + y, v + z)
        if min(d) > 0:
            result[proof.fmt(d)] += mult
    return result


def rows():
    data = archive()
    for key, plan in data["plans"].items():
        outer = data["outer"][plan["outer"]]
        full, rem, groups = profile(plan, outer)
        child = children(groups, *full)
        assert child == plan["child"], key
        cost = sum(len(data["inner"][k]["terms"]) * count for k, count in child.items())
        assert cost >= plan["products"]
        yield [
            key,
            plan["outer"],
            *outer["d"],
            *rem,
            *full,
            cost,
            json.dumps([[n, *g] for g, n in sorted(groups.items())], separators=(",", ":")),
        ]


if __name__ == "__main__":
    if len(sys.argv) == 1:
        writer = csv.writer(sys.stdout, lineterminator="\n")
        writer.writerow(
            ["example", "outer", "p", "d", "q", "l", "m", "r", "u", "t", "v", "cost", "groups"]
        )
        writer.writerows(rows())
    else:
        key, *args = sys.argv[1:]
        p = archive()["plans"][key]
        base = archive()["outer"][p["outer"]]
        full, rem, groups = profile(p, base)
        if args:
            full = list(map(int, args))
        assert len(full) == 3 and min(full) >= 0
        target = [a * b + c for a, b, c in zip(full, base["d"], rem)]
        assert min(target) > 0
        print(
            proof.fmt(target),
            "<=",
            " + ".join(f"{n} R({k})" for k, n in children(groups, *full).items()),
        )

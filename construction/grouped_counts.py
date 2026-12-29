"""Recompute the grouped comparison through dimension 32.

By default, check the reference costs, chosen block lengths and three sums.
With --search PATH, rerun the full fixed-coordinate search using the
compiled grouped_search.cpp. This script does not check coefficients.
"""
import argparse
import csv
from itertools import combinations_with_replacement, product
from math import prod
from pathlib import Path
import subprocess

from grouped import PLAN, blocks, groups, inner, shape

CATALOGUE = Path(__file__).resolve().parents[1] / "catalogue"
N = 32


def table(filename, folder=CATALOGUE):
    with (folder / filename).open(encoding="utf-8", newline="") as fp:
        return {shape(row["format"]): row for row in csv.DictReader(fp)}


def ordered(dims):
    return tuple(sorted(dims))


def replace(dims, axis, length):
    changed = list(dims)
    changed[axis] = length
    return ordered(changed)


def rules():
    divisors = {n: [d for d in range(1, n+1) if n % d == 0] for n in range(1, N+1)}
    by_volume = sorted(combinations_with_replacement(range(1, N+1), 3), key=prod)
    result = {}
    for dims in by_volume:
        sums, products, restrictions = set(), set(), set()
        for axis, n in enumerate(dims):
            if n > 1:
                restrictions.add(replace(dims, axis, n-1))
            for k in range(1, n//2+1):
                sums.add((replace(dims, axis, k), replace(dims, axis, n-k)))
        for p in product(*(divisors[n] for n in dims)):
            q = tuple(n//a for n, a in zip(dims, p))
            if min(prod(p), prod(q)) > 1:
                products.add(ordered((ordered(p), ordered(q))))
        result[dims] = sums, products, restrictions
    return result


def close(costs, operations):
    costs = costs.copy()
    # Restricting to smaller dimensions can enable further sums and products.
    while True:
        previous = costs.copy()
        for dims, (sums, products, _) in operations.items():
            best = costs[dims]
            for a, b in sums:
                best = min(best, costs[a] + costs[b])
            for a, b in products:
                best = min(best, costs[a] * costs[b])
            costs[dims] = best
        for dims in reversed(operations):
            for smaller in operations[dims][2]:
                costs[smaller] = min(costs[smaller], costs[dims])
        if costs == previous:
            return costs


def compare():
    records = table("grouped_reference.csv", Path(__file__).parent / "comparisons")
    ops = rules()
    if records.keys() != ops.keys():
        raise ValueError("incomplete reference table")
    starting = {t: min([prod(t)] + [int(v) for k, v in row.items()
                                     if k not in ("format", "before") and v])
                for t, row in records.items()}
    before = close(starting, ops)
    if any(int(records[t]["before"]) != rank for t, rank in before.items()):
        raise ValueError("inconsistent reference table")
    if before[3, 4, 8] != 73:
        raise ValueError("unexpected ordinary cost for 3x4x8")

    outer = groups()
    direct = {}
    for name, spec in PLAN["blocks"].items():
        terms = blocks(outer, spec["rows"], spec["cols"])
        rank = sum(len(inner(*size)) for _, _, size in terms)
        if rank != spec["rank"] or rank >= before[shape(name)]:
            raise ValueError(f"{name}: unexpected block count")
        direct[shape(name)] = rank

    after = close({t: direct.get(t, r) for t, r in before.items()}, ops)
    changes = {t: (before[t], after[t]) for t in before if before[t] > after[t]}
    expected = {t: (before[t], int(row["products"]))
                for t, row in table("grouped.csv").items()}
    if changes != expected:
        raise ValueError("changes differ from grouped.csv")
    print(len(direct), "direct improvements and", len(changes)-len(direct), "additional sums")
    print("Total decrease", sum(a-b for a, b in changes.values()))
    return before, direct


def mask(indices):
    return sum(1 << i for i in set(indices))


def search(executable, base, costs):
    outer = groups(base)
    lines = [str(len(outer))]
    for weights, pairs in outer.items():
        fields = [len(pairs)]
        for side in range(2):
            fields.append(mask(ij[side] for ij, _ in weights))
            fields.append(mask(ij[side] for uv in pairs for ij in uv[side]))
        lines.append(" ".join(map(str, fields)))
    for h in (8, 1, 2, 3):
        for i in range(1, N+1):
            lines.append(" ".join(str(costs[ordered((h, i, j))]) for j in range(1, N+1)))
    result = subprocess.run([executable.resolve()], input="\n".join(lines)+"\n",
                            check=True, capture_output=True, text=True)
    found = {}
    for line in result.stdout.splitlines():
        count, *lengths = map(int, line.split())
        rows, cols = lengths[:3], lengths[3:]
        computed = sum(costs[ordered(size)] for _, _, size in blocks(outer, rows, cols))
        if computed != count:
            raise ValueError(f"search cost mismatch for {lengths}")
        found[ordered((8, sum(rows), sum(cols)))] = count
    return found


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--search", type=Path, help="path to the optional compiled search")
    args = parser.parse_args()
    costs, direct = compare()
    if args.search:
        for base, n in (("75-ZT", 33), ("75-Q", 30), ("73-Lille", 0)):
            found = search(args.search, base, costs)
            if len(found) != n or any(direct[t] > r for t, r in found.items()):
                raise ValueError(f"{base}: unexpected improvements")
            if base == "75-ZT" and found != direct:
                raise ValueError("best fixed-coordinate costs differ from grouped_plan.json")
            print(base, len(found), "direct improvements")

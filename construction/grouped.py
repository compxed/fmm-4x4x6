"""Reproduce the 33 grouped products and three column sums in GROUPED.md.

Run without arguments for byte comparisons, or with --out DIR to write
all three encodings. The inputs are local. Python 3.10+ suffices.
"""
import argparse
from collections import Counter, defaultdict
from functools import lru_cache
import json
from pathlib import Path

from build import SEEDS, SCHEMES, export, read
from grid import dense, orient, proportional_groups, shape, sparse

PLAN = json.loads(Path(__file__).with_name("grouped_plan.json").read_text())
RANKS = {shape(name): r for name, r in PLAN["inputs"].items()}
# Each entry lists the inner products in the orientation for a column split.
SPLITS = {
    (2, 3, 6): [(2, 3, 3)] * 2,
    (2, 3, 7): [(2, 3, 3), (2, 3, 4)],
    (3, 6, 6): [(3, 6, 3)] * 2,
    (3, 6, 7): [(3, 6, 3), (3, 6, 4)],
    (3, 6, 8): [(3, 6, 4)] * 2,
    (3, 6, 9): [(3, 6, 3)] * 3,
    (3, 7, 8): [(3, 7, 4)] * 2,
}


def groups(base="75-ZT"):
    """Read an outer scheme in orientation <3,8,4>."""
    rank, variant = {"75-ZT": (75, "ZT"), "75-Q": (75, ""), "73-Lille": (73, "Lille")}[base]
    scheme = read(SEEDS, 3, 4, 8, rank, variant=variant)
    if base == "75-ZT" and scheme.name[:-4] + "_ZT.txt" != PLAN["outer"]:
        raise ValueError("unexpected outer scheme")
    terms = orient(sparse(scheme), (3, 4, 8), (3, 8, 4))
    result = proportional_groups(terms)
    expected = {2: 15, 3: 15} if rank == 75 else {1: 60, 2: 5, 3: 1}
    if Counter(map(len, result.values())) != expected:
        raise ValueError("wrong outer group sizes")
    return result


def shift_columns(terms, offset):
    for u, v, w in terms:
        yield (u, {(i, j+offset): x for (i, j), x in v.items()},
               {(i, j+offset): x for (i, j), x in w.items()})


@lru_cache(None)
def inner(p, s, q):
    target = p, s, q
    dims = tuple(sorted(target))
    if dims in SPLITS:
        parts = SPLITS[dims]
        terms, offset = [], 0
        for a, b, n in parts:
            terms.extend(shift_columns(inner(a, b, n), offset))
            offset += n
        return orient(terms, (a, b, offset), target)
    folder = SCHEMES if dims == (3, 4, 9) else SEEDS
    return orient(sparse(read(folder, *dims, RANKS[dims])), dims, target)


def useful_length(weights, pairs, side, lengths):
    """Trim the local axis wherever the input or the output is zero."""
    output = max(lengths[ij[side]] for ij, _ in weights)
    inputs = max(lengths[ij[side]] for uv in pairs for ij in uv[side])
    return min(output, inputs)


def blocks(grouped, rows, cols):
    if len(rows) != 3 or len(cols) != 4 or any(type(n) is not int or n < 1 for n in rows + cols):
        raise ValueError("invalid block lengths")
    for weights, pairs in grouped.items():
        p = useful_length(weights, pairs, 0, rows)
        q = useful_length(weights, pairs, 1, cols)
        yield weights, pairs, (p, len(pairs), q)


def expand(grouped, rows, cols):
    """Embed a different <p,s,q> product in each normalized W group."""
    row_start = [sum(rows[:i]) for i in range(3)]
    col_start = [sum(cols[:j]) for j in range(4)]
    result = []
    for weights, pairs, size in blocks(grouped, rows, cols):
        for u, v, w in inner(*size):
            a, b = defaultdict(int), defaultdict(int)
            for (i, j), x in u.items():
                for (m, n), y in pairs[j][0].items():
                    if i < rows[m]:
                        a[row_start[m]+i, n] += x*y
            for (j, k), x in v.items():
                for (m, n), y in pairs[j][1].items():
                    if k < cols[n]:
                        b[m, col_start[n]+k] += x*y
            c = {(row_start[m]+i, col_start[n]+k): x*y
                 for (m, n), x in weights for (i, k), y in w.items()
                 if i < rows[m] and k < cols[n]}
            result.append(({ij: x for ij, x in a.items() if x},
                           {ij: x for ij, x in b.items() if x}, c))
    dims = sum(rows), 8, sum(cols)
    target = tuple(sorted(dims))
    return target, orient(result, dims, target)


def schemes():
    grouped = groups()
    for name, spec in PLAN["blocks"].items():
        dims, terms = expand(grouped, spec["rows"], spec["cols"])
        if dims != shape(name) or len(terms) != spec["rank"]:
            raise ValueError(f"{name}: unexpected grouped product")
        yield dense(dims, terms)
        if "append" in spec:
            # Put the shared dimension of length eight last before appending.
            _, a, b = dims
            extra = spec["append"]
            width = extra["width"]
            target = a, b, 8+width
            extended = orient(terms, dims, (a, b, 8))
            extended = extended + list(shift_columns(inner(a, b, width), 8))
            if target != shape(extra["format"]) or len(extended) != extra["rank"]:
                raise ValueError(f"{name}: unexpected column sum")
            yield dense(target, extended)
            del extended


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    count = 0
    for scheme in schemes():
        count += export(scheme, args.out)
        print(scheme.name, "TXT JSON Maple", flush=True)
    if count != 108:
        raise SystemExit("Expected 36 products in three encodings")
    print("Wrote" if args.out else "Reproduced byte for byte:", count, "files")

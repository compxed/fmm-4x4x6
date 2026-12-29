"""Reproduce the 18 shortened block schemes and three sums in SHORTENED.md.

Use only the Python standard library. Run with --out DIR to write the files
elsewhere. By default compare all 63 published files byte for byte.
"""
import argparse
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import product
import json
from pathlib import Path

from build import SCHEMES, SEEDS, export, read
from grid import AXES, combine, dense, grouped_terms, orient, shape, sparse


# Each pair identifies the two factors containing an axis. The first gets
# the basis change P, the second gets its inverse transpose. Within a factor
# 0 denotes the row coordinate and 1 the column coordinate.
PAIRS = (((2, 0), (0, 0)), ((0, 1), (1, 0)), ((1, 1), (2, 1)))


def strassen():
    rows = (
        ((1, 0, 0, 1), (1, 0, 0, 1), (1, 0, 0, 1)),
        ((0, 0, 1, 1), (1, 0, 0, 0), (0, 0, 1, -1)),
        ((1, 0, 0, 0), (0, 1, 0, -1), (0, 1, 0, 1)),
        ((0, 0, 0, 1), (-1, 0, 1, 0), (1, 0, 1, 0)),
        ((1, 1, 0, 0), (0, 0, 0, 1), (-1, 1, 0, 0)),
        ((-1, 0, 1, 0), (1, 1, 0, 0), (0, 0, 0, 1)),
        ((0, 1, 0, -1), (0, 0, 1, 1), (1, 0, 0, 0)),
    )
    return [tuple({divmod(i, 2): v for i, v in enumerate(row) if v}
                  for row in term) for term in rows]


def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def bases(e, eta):
    """Send e and eta to the last coordinate lines in dual bases."""
    d = dot(e, eta)
    if not d:
        raise ValueError("eta(e) must be nonzero")
    k = next(i for i, x in enumerate(eta) if x)
    axis = range(len(e))
    p = [[int(i == j) - Fraction(e[i]*eta[j], d) for j in axis] for i in axis if i != k]
    p.append([Fraction(x, d) for x in eta])
    dual = [[int(i == j) - Fraction(eta[i]*int(j == k), eta[k]) for j in axis]
            for i in axis if i != k]
    dual.append(e)
    if any(dot(p[i], dual[j]) != int(i == j) for i in axis for j in axis):
        raise ValueError("invalid dual bases")
    return p, dual


def transform(part, side, matrix):
    values = defaultdict(int)
    for position, x in part.items():
        for i, row in enumerate(matrix):
            if row[position[side]]:
                new = list(position)
                new[side] = i
                values[tuple(new)] += x*row[position[side]]
    return {ij: x for ij, x in values.items() if x}


def blocks(outer, axis, e, eta):
    matrices = bases(e, eta)
    last = len(e) - 1
    for term in outer:
        changed = list(term)
        short = False
        for (f, side), matrix in zip(PAIRS[axis], matrices):
            changed[f] = transform(term[f], side, matrix)
            short |= all(ij[side] == last for ij in changed[f])
        yield changed, short


def expand(target, plan, get):
    outer, inner = shape(plan["outer"]), shape(plan["inner"])
    j, k = plan["axis"], plan["remove"]
    smaller = list(inner)
    smaller[j] -= k
    full, short = get(inner), get(tuple(smaller))
    dims = tuple(a*b - k*(i == j) for i, (a, b) in enumerate(zip(outer, inner)))
    if tuple(sorted(dims)) != target or len(plan["e"]) != outer[j] or not 0 < k < inner[j]:
        raise ValueError(f"{target}: invalid dimensions")

    def embed(left, right, x, y):
        # The shortened block still starts at the same offset as a full block.
        return {(i*inner[x]+p, l*inner[y]+q): a*b
                for (i, l), a in left.items() for (p, q), b in right.items()
                if i*inner[x]+p < dims[x] and l*inner[y]+q < dims[y]}

    result = []
    hits = 0
    for term, use_short in blocks(get(outer), j, plan["e"], plan["eta"]):
        hits += use_short
        for block in (short if use_short else full):
            factors = tuple(embed(a, b, x, y) for a, b, (x, y) in zip(term, block, AXES))
            if all(factors):
                result.append(factors)
    if hits != plan["short_blocks"] or len(result) != plan["products"]:
        raise ValueError(f"{target}: unexpected number of short blocks or products")
    return orient(result, dims, target)


def schemes():
    plan = json.loads(Path(__file__).with_name("shortened_plan.json").read_text())
    inputs = {shape(name): data for name, data in plan["inputs"].items()}

    def get(dims):
        source = tuple(sorted(dims))
        return orient(load(source), source, dims)

    @lru_cache(None)
    def load(dims):
        cost, op, *names = inputs[dims]
        parents = [shape(name) for name in names]
        if op in ("seed", "scheme"):
            terms = sparse(read(SEEDS if op == "seed" else SCHEMES, *dims, cost))
        elif op == "strassen":
            terms = strassen()
        elif op == "classical":
            terms = [({(i, j): 1}, {(j, l): 1}, {(i, l): 1})
                     for i, j, l in product(*map(range, dims))]
        elif op == "grouped":
            # 15 proportional pairs and 15 triples in the 75-term auxiliary.
            source, pair, triple = parents
            raw = grouped_terms(orient(get(source), source, (3, 8, 4)),
                                {2: orient(get(pair), pair, (3, 2, 6)), 3: get(triple)},
                                {2: 15, 3: 15})
            terms = orient(raw, (9, 8, 24), dims)
        else:
            terms = combine(dims, op, *parents, [get(p) for p in parents])
        if len(terms) != cost:
            raise ValueError(f"{dims}: expected {cost} auxiliary products")
        return terms

    shared = {}
    needed = {parent for _, parent, _ in plan["sums"].values()}
    for name, spec in plan["blocks"].items():
        dims = shape(name)
        terms = expand(dims, spec, get)
        if name in needed:
            shared[name] = terms
        yield dense(dims, terms)
    for name, (rank, base, extra) in plan["sums"].items():
        dims = shape(name)
        terms = combine(dims, "sum", shape(base), shape(extra), [shared[base], get(shape(extra))])
        if len(terms) != rank:
            raise ValueError(f"{name}: expected {rank} products")
        yield dense(dims, terms)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    count = 0
    for scheme in schemes():
        count += export(scheme, args.out)
        print(scheme.name, "TXT JSON Maple", flush=True)
    print("Wrote" if args.out else "Reproduced byte for byte:", count, "files")

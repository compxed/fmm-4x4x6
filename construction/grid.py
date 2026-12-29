"""Reproduce the 80-product scheme and 62 consequences, using only Python.

Compare the three published encodings by default, or regenerate them under
--out DIR. The plan includes auxiliary steps that are not release targets.
"""
import argparse
from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import permutations, product
import json
from pathlib import Path

from build import SCHEMES, SEEDS, Scheme, export, read
from grid_349 import grid

AXES = ((0, 1), (1, 2), (0, 2))


def swap_first(s):
    """Exchange axes 0 and 1, transposing U and swapping V,W."""
    def transpose(u):
        return tuple(u[i*s.k+j] for j in range(s.k) for i in range(s.m))

    return Scheme(s.k, s.m, s.n, [(transpose(u), w, v) for u, v, w in s.terms])


def shape(name):
    return tuple(map(int, name.split("x")))


def sparse(s):
    """Store each factor as a map from (row, column) to a nonzero weight."""
    def matrix(row, width):
        return {divmod(i, width): x for i, x in enumerate(row) if x}

    return [tuple(matrix(row, width) for row, width in zip(term, (s.k, s.n, s.n)))
            for term in s.terms]


def dense(dims, terms):
    def matrix(part, a, b):
        row = [0]*(a*b)
        for (i, j), x in part.items():
            row[i*b+j] = x
        return tuple(row)

    return Scheme(*dims, [tuple(matrix(part, dims[x], dims[y])
                                for part, (x, y) in zip(t, AXES)) for t in terms])


def orient(terms, dims, target):
    """Permute the three index spaces, transposing factors as needed."""
    if dims == target:
        return terms
    order = next(p for p in permutations(range(3)) if tuple(dims[i] for i in p) == target)
    factors = []
    for i, j in AXES:
        pair = order[i], order[j]
        factors.append((AXES.index(tuple(sorted(pair))), pair[0] > pair[1]))
    return [tuple({(j, i): x for (i, j), x in t[h].items()} if transpose else t[h]
                  for h, transpose in factors) for t in terms]


def combine(target, op, left, right, inputs):
    """Use the first compatible orientation to fix the output term order."""
    for a, b in product(permutations(left), permutations(right)):
        if op == "sum":
            split = next((h for h in range(3)
                          if all((a[i]+b[i] == d if i == h else a[i] == b[i] == d)
                                 for i, d in enumerate(target))), None)
            if split is None:
                continue
            offset = [a[i] if split == i else 0 for i in range(3)]

            def shift(t):
                return tuple({(i+offset[x], j+offset[y]): v for (i, j), v in part.items()}
                             if split in (x, y) else part for part, (x, y) in zip(t, AXES))

            first = orient(inputs[0], left, a)
            return first + [shift(t) for t in orient(inputs[1], right, b)]

        if op == "product" and all(a[i]*b[i] == d for i, d in enumerate(target)):
            def kron(t, u):
                return tuple({(i*b[x]+k, j*b[y]+l): v*w
                              for (i, j), v in p.items() for (k, l), w in q.items()}
                             for p, q, (x, y) in zip(t, u, AXES))

            first, second = orient(inputs[0], left, a), orient(inputs[1], right, b)
            return [kron(t, u) for t in first for u in second]
    raise ValueError(f"cannot combine {left} and {right} as {op} for {target}")


def restrict(target, parent, terms):
    if any(x > y for x, y in zip(target, parent)):
        raise ValueError("invalid restriction")
    out = []
    for t in terms:
        trimmed = tuple({(i, j): v for (i, j), v in part.items()
                         if i < target[x] and j < target[y]}
                        for part, (x, y) in zip(t, AXES))
        if all(trimmed):
            out.append(trimmed)
    return out


def grouped(small, three, four):
    """Build <9,11,24> from the repeated output factors of <3,11,4>."""
    # The 104-term auxiliary seed is distinct from our new 100-term output.
    source = sparse(read(SEEDS, 3, 4, 11, 104))
    two = combine((3, 2, 6), "sum", (2, 3, 3), (2, 3, 3), [small, small])
    return grouped_terms(orient(source, (3, 4, 11), (3, 11, 4)),
                         {2: two, 3: three, 4: four}, {4: 15, 3: 14, 2: 1})


def proportional_groups(source):
    """Collect proportional W factors and transfer their scales to V."""
    groups = defaultdict(list)
    for u, v, w in source:
        k = w[min(w)]
        weights = tuple(sorted((ij, Fraction(x, k)) for ij, x in w.items()))
        groups[weights].append((u, {ij: x*k for ij, x in v.items()}))
    return groups


def grouped_terms(source, inner, expected):
    """Expand proportional W groups using a <3,s,6> scheme per size s."""
    groups = proportional_groups(source)
    if Counter(map(len, groups.values())) != expected:
        raise ValueError("unexpected multiplicities of W")
    out = []
    for weights, pairs in groups.items():
        # Each pair in the group contributes one inner coordinate.
        for u, v, w in inner[len(pairs)]:
            a, b = defaultdict(int), defaultdict(int)
            for (p, l), x in u.items():
                for (i, j), y in pairs[l][0].items():
                    a[3*i+p, j] += x*y
            for (l, q), x in v.items():
                for (j, k), y in pairs[l][1].items():
                    b[j, 6*k+q] += x*y
            c = {(3*i+p, 6*k+q): x*y for (i, k), x in weights for (p, q), y in w.items()}
            out.append(({ij: x for ij, x in a.items() if x},
                        {ij: x for ij, x in b.items() if x}, c))
    return out


def schemes():
    plan = json.loads(Path(__file__).with_name("grid_plan.json").read_text())
    outputs = plan["outputs"]
    if len(set(outputs)) != 63 or len(outputs) != 63:
        raise ValueError("expected 63 unique outputs")

    # Retain shared parents, but release large single-use products after export.
    uses = Counter(child for _, _, *parts in plan["steps"].values() for child in parts)

    @lru_cache(None)
    def shared(name):
        return build(name)

    def build(name):
        dims = shape(name)
        rank, op, *parts = plan["steps"][name]
        inputs = [shared(p) for p in parts]
        if op == "base":
            terms = sparse(grid())
        elif op in ("seed", "scheme"):
            terms = sparse(read(SEEDS if op == "seed" else SCHEMES, *dims, rank))
        elif op == "classical":
            terms = [({(i, j): 1}, {(j, l): 1}, {(i, l): 1})
                     for i, j, l in product(*map(range, dims))]
        elif op == "grouped":
            terms = grouped(*inputs)
        elif op == "restrict":
            terms = restrict(dims, shape(parts[0]), inputs[0])
        else:
            terms = combine(dims, op, *map(shape, parts), inputs)
        if len(terms) != rank:
            raise ValueError(f"{name}: expected {rank} products, got {len(terms)}")
        return terms

    for name in outputs:
        yield dense(shape(name), shared(name) if uses[name] else build(name))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, help="directory for generated files")
    args = parser.parse_args()
    count = 0
    for s in schemes():
        count += export(s, args.out)
        print(f"{s.m}x{s.k}x{s.n}  {len(s.terms)} products  TXT JSON Maple", flush=True)
    print("Wrote" if args.out else "Reproduced byte for byte:", count, "files")


if __name__ == "__main__":
    main()

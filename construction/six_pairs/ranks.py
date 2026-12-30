"""Check all pair ranks, including the cross terms for one fixed family."""
from collections import defaultdict
from fractions import Fraction
from itertools import permutations
import gzip
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from construction.six_pairs.sumy import coefficients

P = 1_000_000_007


def sparse(row):
    return {i: Fraction(x) for i, x in enumerate(row) if x}


def proportional_groups(layer):
    groups = defaultdict(list)
    for i, row in enumerate(layer):
        a = row[min(row)]
        groups[tuple((j, x / a) for j, x in sorted(row.items()))].append(i)
    return list(groups.values())


def reduce_mod(row):
    return {i: x.numerator * pow(x.denominator, -1, P) % P for i, x in row.items()}


def prove(forms, fixed):
    left = list(map(reduce_mod, forms[(fixed + 1) % 3]))
    right = list(map(reduce_mod, forms[(fixed + 2) % 3]))
    pairs = [(i, i) for i in range(len(left))]
    for group in proportional_groups(forms[fixed]):
        pairs.extend(permutations(group, 2))
    basis = {}
    for i, j in sorted(pairs, key=lambda x: len(left[x[0]]) * len(right[x[1]])):
        vector = {(a, b): u * v % P for a, u in left[i].items() for b, v in right[j].items()}
        while vector:
            pivot = min(vector)
            w = vector[pivot]
            if pivot not in basis:
                factor = pow(w, -1, P)
                basis[pivot] = {k: v * factor % P for k, v in vector.items()}
                break
            for k, v in basis[pivot].items():
                x = (vector.get(k, 0) - w * v) % P
                if x:
                    vector[k] = x
                else:
                    vector.pop(k, None)
        else:
            raise ValueError(f"Dependent column {i}, {j} modulo {P}")
    return len(basis)


def check(name):
    file = coefficients(name)
    data = json.loads(gzip.decompress(file.read_bytes()))
    forms = [list(map(sparse, data[k])) for k in "uvw"]
    if any(len(rows) != 615 for rows in forms):
        raise ValueError("Unexpected product count")
    for fixed, pair in enumerate(["VW", "WU", "UV"]):
        print(name, pair, "rank 615, extended rank", prove(forms, fixed), flush=True)


if __name__ == "__main__":
    for variant in ["shared", "direct"]:
        check(variant)

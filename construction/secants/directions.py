"""Classify rational one-column directions for the bundled blocks."""

import itertools
from pathlib import Path
import sys

# Use the same exact arithmetic and layer maps as the boundary construction.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from boundary_geometry import proof


prime = 5


def red(x):
    return x.numerator * pow(x.denominator, -1, prime) % prime


def reduce_mod(v):
    return {i: red(x) for i, x in v.items() if red(x)}


def encode(slices, a, b):
    lines = [str(a * b * a)]
    for col in slices:
        for idx in itertools.product(range(a), range(b), range(a)):
            lines.append(" ".join(str(red(v.get(idx, 0))) for v in col))
    return ("\n".join(lines) + "\n").encode()


def subtract_mod(v, c, w):
    for k, x in w.items():
        val = (v.get(k, 0) - c * x) % prime
        if val:
            v[k] = val
        elif k in v:
            del v[k]


def eliminate(cols):
    pivots, kernel = {}, []
    for i, col in enumerate(cols):
        v, change = reduce_mod(col), {i: 1}
        while v:
            j = min(v)
            if j not in pivots:
                pivots[j] = v, change
                break
            u, coeff = pivots[j]
            a = v[j] * pow(u[j], -1, prime) % prime
            subtract_mod(v, a, u)
            subtract_mod(change, a, coeff)
        if not v:
            kernel.append(change)
    return pivots, kernel


def quotient(pivots, vec):
    out = dict(vec)
    for k in sorted(pivots):
        if k in out:
            row = pivots[k][0]
            subtract_mod(out, out[k] * pow(row[k], -1, prime) % prime, row)
    return out


def analyse(slices, point, full=False):
    p = point.index(1)
    free = [j for j in range(len(slices)) if j != p]
    cols = []
    for i in range(len(slices[0])):
        row = {}
        for j in free:
            part = dict(slices[j][i])
            add(part, -point[j], slices[p][i])
            row.update({(j, k): x for k, x in part.items()})
        cols.append(row)
    q_loss = len(kernel(cols))
    pivots, relations = eliminate(cols)
    # Differentiate H_j - z_j H_p on each null vector of the stacked map.
    restricted = []
    for rel in relations:
        v = {}
        for i, c in rel.items():
            subtract_mod(v, c, reduce_mod(slices[p][i]))
        restricted.append(v)
    tangent = []
    for j in free:
        col = {}
        for l, v in enumerate(restricted):
            rem = quotient(pivots, {(j, k): z for k, z in v.items()})
            col.update({(l, k): z for k, z in rem.items()})
        tangent.append(col)
    rank = len(eliminate(tangent)[0])
    if not full:
        return len(relations), q_loss, rank
    # For b generic kernel vectors there is no obstruction to lifting.
    # Measure the other kernel vectors in the quotient by this subspace.
    maps = [
        {
            (a, k): x
            for a, col in enumerate(tangent)
            for (i, k), x in col.items()
            if i == b
        }
        for b in range(len(relations))
    ]
    independent = []
    for col in maps:
        if not eliminate(independent + [col])[1]:
            independent.append(col)
    minimum = len(slices) - 1
    for coefs in itertools.product(range(prime), repeat=len(independent)):
        if next((x for x in coefs if x), 0) != 1:
            continue
        vals = {}
        for c, h in zip(coefs, independent):
            subtract_mod(vals, c, h)
        vecs = [
            {k: x for (a, k), x in vals.items() if a == j}
            for j in range(len(slices) - 1)
        ]
        minimum = min(minimum, len(eliminate(vecs)[0]))
    return len(relations), q_loss, rank, len(independent), minimum


def add(v, scale, w):
    for k, x in w.items():
        a = v.get(k, 0) + scale * x
        if a:
            v[k] = a
        elif k in v:
            del v[k]


def kernel(columns):
    pivots = {}
    relations = []
    for i, original in enumerate(columns):
        v, coeff = dict(original), {i: 1}
        while v:
            j = min(v)
            if j not in pivots:
                pivots[j] = v, coeff
                break
            u, vec = pivots[j]
            scale = -proof.div(v[j], u[j])
            add(v, scale, u)
            add(coeff, scale, vec)
        if not v:
            relations.append(coeff)
    return relations

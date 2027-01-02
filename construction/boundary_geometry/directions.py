"""Classify rational one-column directions for the bundled 3x4x9 block."""

import itertools
import subprocess
import sys
from pathlib import Path

import boundary
import proof
from rebuild import fetch


def red(x):
    return x.numerator * pow(x.denominator, -1, 5) % 5


def reduce5(v):
    return {i: red(x) for i, x in v.items() if red(x)}


def inputs(a, b):
    terms = fetch((a, b, 9))
    assert len(terms) == 80
    slices = []
    for j in range(9):
        col = []
        for X, _, W in terms:
            col.append(
                {(i, k, l): x * y for (i, k), x in X.items() for (l, h), y in W.items() if h == j}
            )
        slices.append(col)
    return slices


def encode(slices, a, b):
    lines = [str(a * b * a)]
    for col in slices:
        for idx in itertools.product(range(a), range(b), range(a)):
            lines.append(" ".join(str(red(v.get(idx, 0))) for v in col))
    return ("\n".join(lines) + "\n").encode()


def minus5(v, c, w):
    for k, x in w.items():
        val = (v.get(k, 0) - c * x) % 5
        if val:
            v[k] = val
        elif k in v:
            del v[k]


def eliminate(cols):
    pivots, kernel = {}, []
    for i, col in enumerate(cols):
        v, change = reduce5(col), {i: 1}
        while v:
            j = min(v)
            if j not in pivots:
                pivots[j] = v, change
                break
            u, coeff = pivots[j]
            a = v[j] * pow(u[j], -1, 5) % 5
            minus5(v, a, u)
            minus5(change, a, coeff)
        if not v:
            kernel.append(change)
    return pivots, kernel


def quotient(pivots, vec):
    out = dict(vec)
    for k in sorted(pivots):
        if k in out:
            row = pivots[k][0]
            minus5(out, out[k] * pow(row[k], -1, 5) % 5, row)
    return out


def analyse(slices, point):
    p = point.index(1)
    free = [j for j in range(9) if j != p]
    cols = []
    for i in range(80):
        row = {}
        for j in free:
            part = dict(slices[j][i])
            boundary.add(part, -point[j], slices[p][i])
            row.update({(j, k): x for k, x in part.items()})
        cols.append(row)
    q_loss = len(boundary.kernel(cols))
    pivots, relations = eliminate(cols)
    # Differentiate H_j - z_j H_p on each null vector of the stacked map.
    restricted = []
    for rel in relations:
        v = {}
        for i, c in rel.items():
            minus5(v, c, reduce5(slices[p][i]))
        restricted.append(v)
    tangent = []
    for j in free:
        col = {}
        for l, v in enumerate(restricted):
            rem = quotient(pivots, {(j, k): z for k, z in v.items()})
            col.update({(l, k): z for k, z in rem.items()})
        tangent.append(col)
    rank = len(eliminate(tangent)[0])
    # Separate the kernel vectors with identically zero first-order obstruction.
    # Measure the other kernel vectors in the quotient by this subspace.
    maps = [
        {(j, k): x for j, col in enumerate(tangent) for (i, k), x in col.items() if i == index}
        for index in range(len(relations))
    ]
    independent = []
    for col in maps:
        if not eliminate(independent + [col])[1]:
            independent.append(col)
    minimum = 8
    for coefs in itertools.product(range(5), repeat=len(independent)):
        if next((x for x in coefs if x), 0) != 1:
            continue
        vals = {}
        for c, h in zip(coefs, independent):
            minus5(vals, c, h)
        vecs = [{k: x for (a, k), x in vals.items() if a == j} for j in range(8)]
        minimum = min(minimum, len(eliminate(vecs)[0]))
    return len(relations), q_loss, rank, len(independent), minimum


if __name__ == "__main__":
    exe = Path(sys.argv[1]).resolve()
    for a, b in [(3, 4), (4, 3)]:
        H = inputs(a, b)
        data = subprocess.check_output([exe], input=encode(H, a, b)).decode().splitlines()
        print(a, b, 9, data[-1])
        assert data[-1] == {3: "dist 4=488262 5=3 6=16", 4: "dist 3=488270 5=9 6=2"}[a]
        observed = {}
        for X, Y, W in fetch((a, b, 9)):
            factors = proof.factor(W)
            if len(factors) == 1:
                z = factors[0][1]
                vec = tuple(z.get(j, 0) for j in range(9))
                observed[vec] = observed.get(vec, 0) + 1
        exceptional = set()
        for line in data[:-1]:
            val, s = line.split()
            pt = tuple(int(x) if int(x) < 3 else int(x) - 5 for x in s)
            assert max(map(abs, pt)) == 1 and pt not in exceptional
            exceptional.add(pt)
            stats = analyse(H, pt)
            assert stats == (int(val), int(val), 8, int(val) - b, 8)
            assert (observed[pt] == a) == (int(val) == 6)
            print("".join("0+-"[x] for x in pt), *stats)
        assert exceptional == set(observed)

"""Check the restricted pair spaces in the 40-product outer construction over Q."""

import csv
import sys
from collections import Counter

import proof
from families import parameters
from rebuild import archive, fetch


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


def tensor(x, y):
    return {(i, j): a * b for i, a in x.items() for j, b in y.items()}


def outer_spaces(plan, outer, t, v):
    cols = {}
    counts = Counter()
    for i, ((a, b, c), _, right, fac, W) in enumerate(proof.grouped(plan, outer)):
        counts[b - t, c - v] += 1
        if c == v:
            continue
        X = fac[0][0]
        for j in range(t):
            assert {(r, k + j * 6): x for (r, k), x in X.items()} == fac[j][0]
        tail = proof.trans(W, 1, right[-1][1])
        cols[i] = (b - t, tensor(X, tail))
    return counts, cols


def image(u, t, v, slot, extra):
    # Head includes every coordinate except the selected output column.
    # In the taller product it also includes all entries using input column t.
    big = fetch((u, t + extra, v + 1))
    outside, inside = [], []
    for X, Y, W in big:
        row, head = {}, {}
        for (i, j), x in X.items():
            for (k, l), w in W.items():
                if l == slot and j < t:
                    row[i, j, k] = x * w
                else:
                    head[i, j, k, l] = x * w
        outside.append(head)
        inside.append(row)
    relations = kernel(outside)
    basis = []
    for rel in relations:
        col = {}
        for i, x in rel.items():
            add(col, x, inside[i])
        basis.append(col)
    assert not kernel(basis)
    return basis


# Four outer copies in each row. Negative signs refer to the displayed
# linear relation, with identifiers stored in zero-based order.
FOUR = [
    [(1, -1), (4, 1), (16, -1), (20, 1)],
    [(2, -1), (12, -1), (32, 1), (37, 1)],
    [(5, 1), (9, 1), (35, 1), (39, 1)],
    [(10, 1), (13, -1), (17, -1), (22, 1)],
    [(3, 1), (11, -1), (24, -1), (29, 1)],
    [(7, -1), (14, 1), (27, -1), (30, 1)],
]


def evaluate(k, plan, outer):
    (u, t, v), (l, m, s), _ = parameters(plan, outer)
    assert l == 0 and m in (0, 1) and s in (1, 2)
    counts, cols = outer_spaces(plan, outer, t, v)
    width = len(cols)
    deficiency = len(kernel([c for b, c in cols.values()]))

    def cut(i):
        ident = [list(range(n)) for n in (u, t + cols[i][0], v + 1)]
        x, y, z = plan.get("permutations", {}).get(str(i), ident)
        assert [x, y] == ident[:2]
        return z.index(v)

    slots = set(map(cut, cols))
    assert len(slots) == 1
    slot = slots.pop()
    A = image(u, t, v, slot, 0)
    e = len(A)
    if not m:
        assert (width, deficiency) == {1: (24, 6), 2: (36, 5)}[s]
        gap = deficiency * e
        j = ""
    else:
        assert s == 1 and counts == {(0, 0): 10, (1, 0): 6, (0, 1): 21, (1, 1): 3}
        seen = set()
        for a, rel in enumerate(FOUR):
            vec = {}
            assert sum(cols[i][0] for i, c in rel) == int(a >= 3)
            for i, c in rel:
                assert i not in seen
                seen.add(i)
                add(vec, c, cols[i][1])
            assert not vec
        B = image(u, t, v, slot, 1)
        j = len(kernel(A + B))
        gap = 3 * (e + j)
    cost = sum(len(fetch(proof.tup(x))) * n for x, n in plan["child"].items())
    assert cost - gap >= plan["products"]
    return k, u, t, v, m, s, slot, width, deficiency, e, j, cost, gap, cost - gap, plan["products"]


if __name__ == "__main__":
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(
        [
            "format",
            "u",
            "t",
            "v",
            "middle_tail",
            "right_tail",
            "column",
            "h",
            "d",
            "e",
            "j",
            "raw",
            "guaranteed",
            "bound",
            "final",
        ]
    )
    data = archive()
    for k, plan in data["plans"].items():
        if plan["outer"] == "3x3x6_40@0" and plan["shape"][2] % 3:
            writer.writerow(evaluate(k, plan, data["outer"][plan["outer"]]))

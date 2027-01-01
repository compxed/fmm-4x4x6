"""Verify the linear programs and all coefficient files with exact rational arithmetic."""
import csv
import gzip
import json
import math
import sys
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))

import verify


def require(ok, message):
    if not ok:
        raise ValueError(message)


def expand(graph, inputs, outputs):
    """Apply a linear program to formal basis vectors, keeping sparse exact rows."""
    size, steps, result = graph
    require((size, len(result)) == (inputs, outputs), "wrong map dimensions")
    nodes = [{i: Fraction(1)} for i in range(size)]

    def combine(row):
        require(row, "empty linear combination")
        out = {}
        for source, factor in row:
            require(type(source) is int and 0 <= source < len(nodes), "bad graph edge")
            scale = verify.coefficient(str(factor))
            for j, value in nodes[source].items():
                out[j] = out.get(j, 0) + scale * value
        return {j: value for j, value in out.items() if value}

    for step in steps:
        nodes.append(combine(step))
    return [combine(row) for row in result], sum(len(row)-1 for row in steps + result)


def check(row):
    m, k, n = map(int, row["format"].split("x"))
    rank = int(row["products"])
    name = row["format"] + "_" + row["variant"]
    spec = m, k, n, rank
    require(spec in verify.LINEAR_GRAPHS, name)
    # The reference circuit at width 21 uses an existing input of another construction.
    with gzip.open(ROOT / row["json"], "rt") as source:
        data = json.load(source)
    require(data["n"] == [m, k, n] and data["m"] == rank, name)
    forms = []
    for key, width in zip("uvw", (m*k, k*n, n*m)):
        require(len(data[key]) == rank and all(len(r) == width for r in data[key]), name)
        forms.append([{j: verify.coefficient(str(x)) for j, x in enumerate(r) if x}
                      for r in data[key]])
    weights = [x for side in forms for line in side for x in line.values()]
    require(len(weights) == int(row["nnz"]) and max(map(abs, weights)) == Fraction(row["max_abs"]), name)
    require(math.lcm(*(x.denominator for x in weights)) == int(row["denominator_lcm"]), name)
    require(len(weights)-2*rank-m*n == int(row["direct_adds"]), name)

    with gzip.open(ROOT / row["graph"], "rt") as f:
        left, right, output = json.load(f)
    u, a = expand(left, m*k, rank)
    v, b = expand(right, k*n, rank)
    z, c = expand(output, rank, m*n)
    # Circuit outputs are in ordinary row order, MMC stores transposed weights.
    w = [{} for _ in range(rank)]
    for index, value in enumerate(z):
        i, j = divmod(index, n)
        for t, x in value.items():
            w[t][j*m+i] = x
    require([u, v, w] == forms, name + " graph differs from coefficients")
    require([a, b, c, a+b+c] == [int(row[t]) for t in
            ("adds_u", "adds_v", "adds_output", "adds")], name + " addition count")

    if row["variant"] == "reference":
        terms = [[list(f.items()) for f in term] for term in zip(*forms)]
        scales = [math.lcm(*(x.denominator for r in side for x in r.values())) for side in forms]
        verify.exact(terms, scales, m, k, n, True)
    else:
        for key in ("json", "txt", "maple"):
            path = ROOT / row[key]
            terms, scales = verify.parse(path, *spec)
            columns = key != "txt"
            for t, (lhs, rhs, weight) in enumerate(terms):
                weights = dict(weight) if columns else {(i % n)*m + i//n: x for i, x in weight}
                require((dict(lhs), dict(rhs), weights) == (u[t], v[t], w[t]), str(path))
            verify.exact(terms, scales, m, k, n, columns)
    print(f"{name}: {rank} products, {a+b+c} additions, {(m*k*n)**2} equations per encoding")


def undo_basis(row, moves):
    """Recover the two input blocks using the inverse shears in trace coordinates."""
    n = int(row["format"].split("x")[-1])
    width = 16 if n == 23 else 14
    split = 176 if n == 23 else 154
    dims = (3, 5, n)
    with gzip.open(ROOT / row["json"], "rt") as source:
        scheme = json.load(source)
    parts = [[], []]
    for index, term in enumerate(zip(*(scheme[k] for k in "uvw"), strict=True)):
        mats = []
        for i, flat in enumerate(term):
            length = dims[(i+1) % 3]
            mats.append([list(map(Fraction, flat[j:j+length])) for j in range(0, len(flat), length)])
        for axis, s, t, sign in reversed(moves):
            for line in mats[axis]:
                line[t] -= sign * line[s]
            following = mats[(axis+1) % 3]
            following[s] = [x + sign*y for x, y in zip(following[s], following[t])]
        u, v, w = mats
        first = index < split
        lo, hi = (0, width) if first else (width, n)
        require(not any(any(line[:lo] + line[hi:]) for line in v)
                and not any(map(any, w[:lo] + w[hi:])), "unexpected cross-block weights")
        parts[int(not first)].append((u, [line[lo:hi] for line in v], w[lo:hi]))
    return parts


def check_bases(rows):
    steps = json.loads((HERE / "basis.json").read_text())
    blocks = {}
    for row in rows:
        key = row["format"] + "_" + row["variant"]
        if row["variant"] not in ("accuracy", "additions"):
            continue
        parts = undo_basis(row, steps.pop(key))
        for block in parts:
            width = len(block[0][2])
            require(block == blocks.setdefault(width, block), f"different inputs of width {width}")
    require(not steps and {k: len(v) for k, v in blocks.items()} == {14: 154, 16: 176, 3: 36, 7: 79},
            "unexpected block plan")
    return blocks


if __name__ == "__main__":
    with (HERE / "variants.csv").open() as source:
        rows = list(csv.DictReader(source))
    expected = {(n, label) for n in (17, 21, 23) for label in ("additions", "accuracy")}
    expected.update({(17, "denominator"), (21, "reference")})
    require(len(rows) == len(expected) and
            {(int(r["format"].split("x")[2]), r["variant"]) for r in rows} == expected,
            "unexpected variant list")
    for row in rows:
        check(row)
    check_bases(rows)

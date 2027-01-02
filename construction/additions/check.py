"""Verify the addition schedules using exact arithmetic and no construction code.

Run python3 construction/additions/check.py from the repository root.
"""
import gzip
import json
from fractions import Fraction
from hashlib import sha256
from math import lcm, prod
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
# Bind each program to the exact dense factors it implements. Future catalogue
# selections may use other factors for the same dimensions and product count.
SOURCES = {
    (4, 4, 4): (
        "schemes/4x4x4_m48_Q.json.gz",
        "9dd4e69b31445d3925b7ca86db7d1a58f37228292f9e48dccaa7ebbe1b022403",
    ),
    (12, 12, 12): (
        "schemes/dual_blocks/12x12x12_m1038_Q.json.gz",
        "4b07d6f7fdb4c8fcc5807d8c8a5a4b0639f1e419d01e266789dc387879ab2f5f",
    ),
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read(path, digest, json_digest=None):
    raw = path.read_bytes()
    require(sha256(raw).hexdigest() == digest, f"SHA-256 mismatch for {path}")
    data = gzip.decompress(raw)
    if json_digest is not None:
        require(sha256(data).hexdigest() == json_digest, f"JSON SHA-256 mismatch for {path}")
    return json.loads(data, parse_float=Fraction)


def expand(program, side, inputs, outputs):
    """Expand every reference to a sparse form in the original inputs."""
    helpers = program[side + "_fresh"]
    rows = program[side]
    require(len(rows) == outputs, f"Wrong number of {side} rows")
    forms = [{i: Fraction(1)} for i in range(inputs)]
    used = set()
    additions = 0

    def evaluate(row):
        nonlocal additions
        require(row, f"Empty {side} expression")
        total = {}
        for term in row:
            i, value = term["index"], term["value"]
            require(type(i) is int and 0 <= i < len(forms), f"Invalid {side} reference {i}")
            require(type(value) in (int, Fraction) and value != 0, f"Invalid {side} weight")
            require(value.denominator.bit_count() == 1, f"Non-dyadic {side} weight")
            used.add(i)
            for k, coefficient in forms[i].items():
                total[k] = total.get(k, 0) + value * coefficient
        additions += len(row) - 1
        result = {k: x for k, x in total.items() if x}
        require(result, f"Zero {side} expression")
        return result

    for helper in helpers:
        forms.append(evaluate(helper))
    result = [evaluate(row) for row in rows]
    # Helpers only refer backwards. If a chain is unused, its last helper
    # will have no references at all.
    require(all(i in used for i in range(inputs, len(forms))), f"Unused {side} helper")
    return result, additions


def check_product(dims, factors):
    """Accumulate the ordered product tensor with a common integer scale."""
    m, k, n = dims
    scale = lcm(*(x.denominator for side in factors for row in side for x in row.values()))

    def integers(row):
        return [(i, x.numerator * (scale // x.denominator)) for i, x in row.items()]

    # One row per pair of input entries. Each row contains all outputs in
    # column-major order, j*m+i for C[i,j].
    tensor = [[0] * (m * n) for _ in range((m * k) * (k * n))]
    for u, v, w in zip(*factors, strict=True):
        right, output = integers(v), integers(w)
        for a, x in integers(u):
            for b, y in right:
                row = tensor[a * (k * n) + b]
                xy = x * y
                for c, z in output:
                    row[c] += xy * z

    unit = scale ** 3
    for a in range(m * k):
        i, h = divmod(a, k)
        for b in range(k * n):
            g, j = divmod(b, n)
            expected = [0] * (m * n)
            if h == g:
                expected[j * m + i] = unit
            if tensor[a * (k * n) + b] != expected:
                raise ValueError(f"Incorrect coefficient vector for A[{i},{h}] B[{g},{j}]")


def check(entry):
    dims = tuple(entry["format"])
    m, k, n = dims
    source, digest = SOURCES[dims]
    require(any(url.endswith("/" + source) for url in entry["built_from"]), "Wrong source")
    dense = read(ROOT / source, digest)
    rank = dense["m"]
    require(entry["rank"] == rank and entry["class"] == "Q", "Invalid rank or class")
    require(entry["layout"] == "sparse-rows" and entry["c_order"] == "column-major",
            "Invalid schedule layout")
    path = ROOT / entry["path"]
    require(path.parent == HERE, "Invalid schedule directory")
    program = read(path, entry["sha256"], entry["json_sha256"])
    require(program["n"] == dense["n"] == list(dims) and program["m"] == rank,
            "Dimensions or product count disagree")

    u, a = expand(program, "u", m * k, rank)
    v, b = expand(program, "v", k * n, rank)
    outputs, c = expand(program, "w", rank, m * n)
    # The schedule has one row per output. The dense file has one per product.
    w = [{} for _ in range(rank)]
    for j, output in enumerate(outputs):
        for t, value in output.items():
            w[t][j] = value

    factors = u, v, w
    for side, rows, width in zip("uvw", factors, (m * k, k * n, m * n)):
        for t, (actual, reference) in enumerate(zip(rows, dense[side], strict=True)):
            require(len(reference) == width and all(
                actual.get(i, 0) == Fraction(x) for i, x in enumerate(reference)
            ), f"{path.name} differs from {source} at {side}[{t}]")

    direct = sum(len(row) - 1 for side in (u, v, outputs) for row in side)
    reduced = a + b + c
    require(program["complexity"] == {"naive": direct, "reduced": reduced}, "Wrong costs")
    fmt = "x".join(map(str, dims))
    require(path.name == f"{fmt}_m{rank}_Q_cr{reduced}_cn{direct}_reduced.json.gz",
            "Schedule filename disagrees with computed counts")
    check_product(dims, factors)
    print(f"{fmt} OK | {rank} products | {direct} direct additions | "
          f"{a} + {b} + {c} = {reduced} shared | {prod(dims) ** 2} equations")


def main():
    index = json.loads((HERE / "matmulcatalog-index.json").read_bytes())
    require(index["spec"] == "matmulcatalog-index/1", "Unexpected index version")
    entries = index["schemes"]
    require(sorted(tuple(e["format"]) for e in entries) == sorted(SOURCES),
            "Missing, duplicate or unexpected schedule")
    for entry in entries:
        check(entry)


if __name__ == "__main__":
    main()

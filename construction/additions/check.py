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
VARIANTS = HERE.with_name("addition_variants")

# Bind each program to the exact dense factors it implements. Future catalogue
# selections may use other factors for the same dimensions and product count.
SOURCES = {
    (HERE, (4, 4, 4)): (
        "schemes/4x4x4_m48_Q.json.gz",
        "9dd4e69b31445d3925b7ca86db7d1a58f37228292f9e48dccaa7ebbe1b022403",
    ),
    (HERE, (12, 12, 12)): (
        "schemes/dual_blocks/12x12x12_m1038_Q.json.gz",
        "4b07d6f7fdb4c8fcc5807d8c8a5a4b0639f1e419d01e266789dc387879ab2f5f",
    ),
    (HERE, (4, 4, 6)): (
        "schemes/variants/4x4x6_m72_Q.json.gz",
        "0360092114817da17a6ca232ff19e3e01c11420dedd0772a1a3c5c34284a8f05",
    ),
    (VARIANTS, (4, 4, 4)): (
        "construction/addition_variants/4x4x4_m48_Q_factors.json.gz",
        "d4fb427809b28c1c3c32dbddadf18db278685f60097e32168bc833002d03e4b8",
    ),
    (VARIANTS, (12, 12, 12)): (
        "construction/addition_variants/12x12x12_m1038_Q_factors.json.gz",
        "042d7ab9c4ff4b8afdd5bb7d8539fcccc95c2da94237e5c6d1187c96e6a44d98",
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


def check(entry, directory):
    dims = tuple(entry["format"])
    m, k, n = dims
    source, digest = SOURCES[directory, dims]
    require(entry["dense_file"] == source and entry["dense_sha256"] == digest,
            "Incorrect factor file or digest")
    require(any(url.endswith("/" + source) for url in entry["built_from"]), "Wrong source")
    dense = read(ROOT / source, digest)
    rank = dense["m"]
    require(entry["rank"] == rank and entry["class"] == "Q", "Invalid rank or class")
    require(entry["layout"] == "sparse-rows" and entry["c_order"] == "column-major",
            "Invalid schedule layout")
    path = ROOT / entry["path"]
    require(path.parent == directory, "Invalid schedule directory")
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
    # MMC counts non-unit weights and a negation for a row of just -1s.
    scalar_ops = sum(
        sum(abs(t["value"]) != 1 for t in row) + int(all(t["value"] == -1 for t in row))
        for side in "uvw" for row in program[side + "_fresh"] + program[side]
    )
    require(entry["adds"] == reduced and entry["scalar_ops"] == scalar_ops,
            f"Wrong indexed costs for {path.name}")
    fmt = "x".join(map(str, dims))
    require(path.name == f"{fmt}_m{rank}_Q_cr{reduced}_cn{direct}_reduced.json.gz",
            "Schedule filename disagrees with computed counts")
    check_product(dims, factors)
    print(f"{fmt} OK | {rank} products | {direct} direct additions | "
          f"{a} + {b} + {c} = {reduced} shared | "
          f"{scalar_ops} scalar ops | {prod(dims) ** 2} equations")


def check_flex():
    """Compare both integer decoders before the final division by eight."""
    folder = HERE / "flex"
    dense = json.loads((folder / "factors.json").read_bytes())
    require(dense["n"] == [4, 4, 4] and dense["m"] == 48, "Unexpected Flex shape")
    factors = []
    for side in "uvw":
        require(len(dense[side]) == 48 and all(len(r) == 16 for r in dense[side]),
                "Unexpected Flex matrix size")
        factors.append([{i: Fraction(x) for i, x in enumerate(r) if x} for r in dense[side]])
    check_product((4, 4, 4), factors)
    for count, shifts in ((120, 52), (96, 35)):
        program = json.loads((folder / f"decoder{count}.json").read_bytes())
        weights = [t["value"] for row in program["w_fresh"] + program["w"] for t in row]
        require(all(type(x) is int for x in weights), "Non-integral decoder")
        require(sum(abs(x) > 1 for x in weights) == shifts, "Incorrect weight count")
        outputs, additions = expand(program, "w", 48, 16)
        require(additions == count, "Incorrect decoder addition count")
        # Decoder outputs are row-major. Dense W uses column-major coordinates.
        for j, out in enumerate(outputs):
            i, k = divmod(j, 4)
            expected = {t: 8 * r[k * 4 + i] for t, r in enumerate(factors[2]) if k * 4 + i in r}
            require(out == expected, f"Incorrect Flex decoder at output {j}")
    print("Flex OK | 48 products | 120 and 96 additions | identical integer output maps")


def main():
    for directory in (HERE, VARIANTS):
        index = json.loads((directory / "matmulcatalog-index.json").read_bytes())
        require(index["spec"] == "matmulcatalog-index/1", "Unexpected index version")
        entries = index["schemes"]
        paths = sorted(ROOT / e["path"] for e in entries)
        require(paths == sorted(directory.glob("*_reduced.json.gz")),
                "Missing, duplicate or unindexed schedule")
        expected = {d for base, d in SOURCES if base == directory}
        require({tuple(e["format"]) for e in entries} == expected,
                "Missing or unexpected format")
        for entry in entries:
            check(entry, directory)
    check_flex()


if __name__ == "__main__":
    main()

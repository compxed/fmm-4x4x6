"""Reconstruct the 64 schemes and compare their coefficients with the MMC files."""
import argparse
import csv
import hashlib
import json
import sys
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction
from functools import lru_cache
from math import lcm
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
from construction.grid_variants import rebuild as grid
from construction.pair_reductions.balance import balance


def index(name, key):
    with (HERE / name).open(encoding="utf-8", newline="") as src:
        return {r[key]: r for r in csv.DictReader(src)}


RESULTS = index("results.csv", "format")
INPUTS = index("inputs.csv", "block")
REDUCTIONS = json.loads((HERE / "reductions.json").read_bytes())
GRIDS = json.loads((HERE / "grids.json").read_bytes())
BLOCKS = json.loads((HERE / "blocks.json").read_bytes())


def load(path, digest):
    file = ROOT / path
    if hashlib.sha256(file.read_bytes()).hexdigest() != digest:
        raise ValueError(f"Checksum mismatch for {path}")
    return grid.unjson(file)


@lru_cache(None)
def component(key):
    row = INPUTS[key]
    return load(row["json"], row["sha256"])


def inner(dims):
    key = grid.fmt(sorted(dims))
    if key in GRIDS:
        row = RESULTS[key]
        source, terms = load(row["json"], row["sha256"])
    else:
        source, terms = component("inner/" + key)
    return grid.permute(terms, source, tuple(dims))


def add(row, weight, other):
    result = row.copy()
    for pos, x in other.items():
        value = result.get(pos, 0) + weight * x
        if value:
            result[pos] = grid.Q(value)
        else:
            result.pop(pos, None)
    return result


def check_relation(terms, axis, relation):
    """Clear denominators and check a sparse sum of pairs over the integers."""
    parts = []
    common = 1
    for i, weight in relation.items():
        a, b = terms[i][axis], terms[i][(axis + 1) % 3]
        da = lcm(*(x.denominator for x in a.values()))
        db = lcm(*(x.denominator for x in b.values()))
        parts.append((a, b, da, db, weight))
        common = lcm(common, da * db * weight.denominator)
    residual = defaultdict(int)
    for a, b, da, db, weight in parts:
        scale = weight.numerator * (common // (da * db * weight.denominator))
        right = [(j, int(y * db)) for j, y in b.items()]
        for i, x in a.items():
            left = int(x * da) * scale
            for j, y in right:
                residual[i, j] += left * y
    if any(residual.values()):
        raise ValueError("Invalid pair relation")


def eliminate(terms, step):
    axis = step["pair"]
    other = (axis + 2) % 3
    rows = {int(p): {int(i): grid.Q(v) for i, v in row.items()}
            for p, row in step["rows"].items()}
    output = [list(term) for term in terms]
    for pivot, row in rows.items():
        if row.get(pivot) != 1 or row.keys() & rows.keys() != {pivot}:
            raise ValueError(f"Invalid pivot {pivot}")
        check_relation(terms, axis, row)
        for i, weight in row.items():
            if i != pivot:
                output[i][other] = add(output[i][other], -weight, terms[pivot][other])
    return [tuple(t) for i, t in enumerate(output) if i not in rows and t[other]]


def flip(terms, axis, i, j, weight):
    """Apply opposite shears to two terms with proportional third factors."""
    b, c = (axis + 1) % 3, (axis + 2) % 3
    x, y = list(terms[i]), list(terms[j])
    key = min(x[c])
    ratio = Fraction(y[c][key], x[c][key])
    assert y[c] == {pos: ratio * v for pos, v in x[c].items()}
    x[axis] = add(x[axis], ratio * weight, y[axis])
    y[b] = add(y[b], -weight, x[b])
    terms[i], terms[j] = tuple(x), tuple(y)


def place(terms, source, target, offset):
    result = grid.permute(terms, source, target)
    for axis, delta in enumerate(offset):
        if delta:
            result = grid.shift(result, axis, delta)
    return result


def replace(terms, step):
    key = step["replace"]
    base, result = REDUCTIONS[key], RESULTS[key]
    dims, before = load(base["source"], base["sha256"])
    target = tuple(dims[step["axes"].index(i)] for i in range(3))
    start = step["start"]
    block = slice(start, start + len(before))
    assert terms[block] == place(before, dims, target, step["offset"])
    shape, after = load(result["json"], result["sha256"])
    assert dims == shape
    terms[block] = place(after, dims, target, step["offset"])


def reduce_scheme(name, plan):
    terms = []
    if "source" in plan:
        dims, terms = load(plan["source"], plan["sha256"])
        assert dims == grid.shape(name)
    for step in plan["steps"]:
        if "assemble" in step:
            for part in step["assemble"]:
                dims, block = load(part["file"], part["sha"])
                assert len(block) == part["rank"]
                terms.extend(place(block, dims, tuple(part["oriented"]), part["offset"]))
        else:
            assert len(terms) == step["before"]
            if "rows" in step:
                terms = eliminate(terms, step)
            elif "flip" in step:
                for axis, i, j, weight in step["flip"]:
                    flip(terms, axis, i, j, grid.Q(weight))
            else:
                replace(terms, step)
        assert len(terms) == step["after"]
    for a, b, ids in plan.get("scales", []):
        u, v = Fraction(a), Fraction(b)
        for i in ids:
            terms[i] = tuple({pos: grid.Q(x * s) for pos, x in row.items()}
                             for row, s in zip(terms[i], (u, v, 1 / (u * v))))
    return balance(terms) if plan.get("balance") else terms


def restrict(terms, widths, base):
    """Map the retained coordinates of each padded block to consecutive positions."""
    maps = [{i * size + j: sum(axis[:i]) + j
             for i, width in enumerate(axis) for j in range(width)}
            for size, axis in zip(base, widths)]
    for term in terms:
        triad = tuple({(maps[a][i], maps[b][j]): x for (i, j), x in row.items()
                       if i in maps[a] and j in maps[b]}
                      for (a, b), row in zip(grid.AX, term))
        if all(triad):
            yield triad


def grouped_grid(name, plan):
    shape, outer = component(plan["source"])
    base = plan["base"]
    dims = tuple(plan["dims"])
    rows = [list(term) for term in outer]
    sizes = [base.copy() for _ in rows]
    widths = []
    for axis, ((e, f), count, cut) in enumerate(zip(plan["EF"], plan["smallCount"], plan["cut"])):
        n, width = shape[axis], base[axis]
        widths.append([width] * (n - count) + [width - cut] * count)
        if not count:
            continue
        matrices = grid.basis(e, f)
        if count != 1:
            assert count == n - 1
            matrices = [mat[-1:] + mat[:-1] for mat in matrices]
        hits = 0
        for i, row in enumerate(rows):
            short = False
            for (k, j), matrix in zip(grid.INC[axis], matrices):
                row[k] = grid.along(row[k], j, matrix)
                short |= all(pos[j] >= n - count for pos in row[k])
            if short:
                sizes[i][axis] -= cut
                hits += 1
        assert hits == plan["h"][axis]
    assert tuple(map(sum, widths)) == dims
    groups = plan["groups"]
    used = {i for _, *ids in groups for i in ids}
    assert len(used) == sum(len(group) - 1 for group in groups)
    units = groups + [[None, i] for i in range(len(rows)) if i not in used]
    full = tuple(a * n for a, n in zip(base, shape))
    terms = []
    for axis, *ids in units:
        block, _ = grid.merge([rows[i] for i in ids], axis, [sizes[i] for i in ids],
                              base, full, lookup=inner)
        terms.extend(restrict(block, widths, base))
    assert len(terms) <= plan["cost"]
    terms = grid.permute(terms, dims, grid.shape(name))
    if any(abs(x) != 1 for t in terms for row in t for x in row.values()):
        terms, _ = grid.optimize(terms)
    for step in plan.get("steps", []):
        assert len(terms) == step["before"]
        terms = eliminate(terms, step)
        assert len(terms) == step["after"]
    return terms


def combine(name, plan):
    dims = grid.shape(name)
    parts = plan["parts"]
    if "axis" in plan:
        axis = plan["axis"]
        left, right = parts
        terms = inner(left) + grid.shift(inner(right), axis, left[axis])
    else:
        base = parts[0]
        widths = [(a, n - a) for a, n in zip(base, dims)]
        rows = [list(t) for t in grid.strassen()]
        sizes = [base.copy() for _ in rows]
        for axis, ((e, f), (a, b)) in enumerate(zip(plan["ef"], widths)):
            if a == b:
                continue
            matrices = grid.basis(e, f)
            for i, row in enumerate(rows):
                for (k, j), matrix in zip(grid.INC[axis], matrices):
                    row[k] = grid.along(row[k], j, matrix)
                    if all(pos[j] == 1 for pos in row[k]):
                        sizes[i][axis] = b
        assert sorted(sizes) == sorted(parts)
        terms = []
        for row, size in zip(rows, sizes):
            block, _ = grid.merge([row], None, [size], base, dims, lookup=inner)
            terms.extend(block)
    return balance(terms)


def rebuild(name):
    if name in REDUCTIONS:
        terms = reduce_scheme(name, REDUCTIONS[name])
    elif name in GRIDS:
        terms = grouped_grid(name, GRIDS[name])
    else:
        terms = combine(name, BLOCKS[name])
    row = RESULTS[name]
    if len(terms) != int(row["products"]) or (grid.shape(name), terms) != load(row["json"], row["sha256"]):
        raise ValueError(f"Coefficients do not match for {name}")
    return name, len(terms)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable all consistency checks")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("formats", nargs="*", help="e.g. 3x9x20 19x25x32")
    parser.add_argument("--jobs", type=int, default=1)
    args = parser.parse_args()
    assert len(RESULTS) == len(REDUCTIONS) + len(GRIDS) + len(BLOCKS) == 64
    assert RESULTS.keys() == REDUCTIONS.keys() | GRIDS.keys() | BLOCKS.keys()
    if args.jobs < 1 or set(args.formats) - RESULTS.keys():
        parser.error("Choose valid formats and a positive number of jobs")
    with ProcessPoolExecutor(args.jobs) as pool:
        for name, count in pool.map(rebuild, args.formats or RESULTS):
            print(name, count, "OK", flush=True)

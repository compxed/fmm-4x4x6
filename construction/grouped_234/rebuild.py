"""Reproduce the 24 inputs and 14 complete coefficient sets from the small seeds."""
import argparse
import csv
import gzip
import hashlib
import json
import sys
import tempfile
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
from construction.coordinates.cuts import rebuild as cuts
from construction.grid_variants import rebuild as g
from construction.grouped_234.components import small, source

PLANS = json.loads((HERE / "plans.json").read_bytes())
BLOCKS = json.loads((HERE / "blocks.json").read_bytes())


def rows(path):
    with path.open(newline="") as stream:
        return list(csv.DictReader(stream))


INNER = {r["format"]: r for r in rows(HERE / "inner.csv")}


def check_record(row, z, out):
    dims = g.shape(row["format"])
    assert len(z) == int(row["products"])
    with tempfile.TemporaryDirectory() as tmp:
        target = Path(tmp) / "product.json.gz"
        g.emit(target, dims, z)
        raw = target.read_bytes()
        if out is None:
            expected = gzip.decompress((ROOT / row["json"]).read_bytes())
            if gzip.decompress(raw) != expected:
                raise ValueError(f"Different coefficients in {row['json']}")
        else:
            if "json_sha256" in row:
                if hashlib.sha256(gzip.decompress(raw)).hexdigest() != row["json_sha256"]:
                    raise ValueError(f"Unexpected JSON digest for {row['json']}")
            dest = out / row["json"]
            dest.parent.mkdir(parents=True, exist_ok=True)
            with dest.open("xb") as file:
                file.write(raw)
    print(f"{row['json']} OK", flush=True)


@lru_cache(None)
def component(shape, swap):
    dims = g.norm(shape)
    result = g.permute(small(g.fmt(dims)), dims, shape)
    if swap is not None and shape == (6, 12, 8):
        p = list(range(12))
        p[swap], p[11] = p[11], p[swap]
        matrix = [[int(i == j) for i in p] for j in range(12)]
        result = cuts.transform(result, 1, matrix, matrix)
    return result


def verify_elimination(terms, reduced):
    """Replay the twelve signed relations without searching for dependencies."""
    proof = json.loads((HERE / "elimination.json").read_bytes())
    assert len(proof) == 12 and len(terms) == 7352
    replay = list(terms)
    touched = set()
    for entry in proof:
        ids = entry["terms"]
        k = "UVW".index(entry["common"])
        assert k in (1, 2)
        b = 3 - k
        h = list(map(int, entry["relation_on_U"]))
        c = list(map(int, entry["proportionality"]))
        assert len(h) == len(c) == len(set(ids)) == len(ids) == 3
        assert set(h + c) <= {-1, 1} and c[0] == 1
        assert all(0 <= i < len(terms) for i in ids) and not touched.intersection(ids)
        touched.update(ids)
        first = terms[ids[0]]
        residual = {}
        for i, sign, weight in zip(ids, c, h):
            assert terms[i][k] == {p: sign * x for p, x in first[k].items()}
            cuts.add(residual, terms[i][0], weight)
        assert not residual
        # Solve the relation for U_0. The reciprocal of each sign is itself.
        for j in (1, 2):
            t = list(terms[ids[j]])
            t[b] = t[b].copy()
            cuts.add(t[b], first[b], -h[j] * h[0] * c[0] * c[j])
            replay[ids[j]] = tuple(t)
        replay[ids[0]] = None
    assert len(touched) == 36 and [t for t in replay if t is not None] == reduced
    print("Replayed all 12 eliminations for 12x32x35.", flush=True)


def build(row, out):
    name = row["format"]
    plan = PLANS[name]
    _, outer = g.seed(source(plan["source"]))
    terms, sizes = g.rotated(outer, plan)
    groups = plan["groups"]
    used = {j for _, *ids in groups for j in ids}
    assert len(used) == sum(len(group) - 1 for group in groups)
    units = groups + [[None, j] for j in range(len(terms)) if j not in used]
    dims = tuple(plan["dims"])
    rank = int(row["products"])
    swap = None
    if name == "12x32x35" and rank == 7340:
        swap = 6 if "swap6" in row["json"] else 0
    z = []
    count = Counter()
    for axis, *ids in units:
        block, shape = g.merge([terms[i] for i in ids], axis, [sizes[i] for i in ids],
                               plan["base"], dims, lookup=lambda d: component(d, swap))
        key = g.fmt(g.norm(shape))
        assert len(block) == int(INNER[key]["products"])
        count[key] += 1
        z.extend(block)
    assert count == BLOCKS[name] and len(z) == plan["cost"]
    z = g.permute(z, dims, g.norm(dims))
    if name == "12x32x35" and rank < 7352:
        log = []
        original = z
        z = cuts.squeeze(original.copy(), log)
        if swap == 0:
            verify_elimination(original, z)
        assert len(log) == 7352 - rank
    z, den = g.optimize(z)
    assert den == int(row["denominator_lcm"])
    check_record(row, z, out)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, default=1)
    parser.add_argument("--out", type=Path, help="write JSON files under a new directory instead of comparing")
    parser.add_argument("formats", nargs="*")
    args = parser.parse_args()
    if args.jobs < 1:
        parser.error("--jobs must be positive")
    unknown = set(args.formats) - PLANS.keys()
    if unknown:
        parser.error(f"Unknown formats {sorted(unknown)}")
    for record in rows(HERE / "sources.csv"):
        raw = source(record["file"]).read_bytes()
        if hashlib.sha256(raw).hexdigest() != record["sha256"]:
            raise ValueError(record["file"])
    for f, row in INNER.items():
        check_record(row, small(f), args.out)
    jobs = [r for p in ("results.csv", "alternatives.csv")
            for r in rows(HERE / p) if not args.formats or r["format"] in args.formats]
    if args.jobs == 1:
        for record in jobs:
            build(record, args.out)
    else:
        with ProcessPoolExecutor(args.jobs) as pool:
            list(pool.map(build, jobs, [args.out] * len(jobs)))
    print(f"Reproduced {len(INNER)} inner schemes and {len(jobs)} expanded schemes exactly.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O.")
    main()

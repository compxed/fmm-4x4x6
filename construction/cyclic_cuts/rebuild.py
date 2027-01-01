"""Reconstruct cyclic cuts and their compositions without reading the target files."""

import argparse
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
import gzip
import json
from pathlib import Path
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
if not __package__:
    sys.path.insert(0, str(HERE.parents[1]))

from construction.cyclic_cuts.windows import build
from construction.diagonal.assemble import apply_operations
from construction.diagonal.combine import compose, fmt, permute
from construction.diagonal.project import as_json, remove
from construction.window_cuts.check import load


def factors(d):
    n = d["n"]
    return [np.array(d[k], dtype=object).reshape(-1, n[i], n[(i+1) % 3])
            for i, k in enumerate("uvw")]


def project(raw, length, operations):
    """Quotient by the last short label and the sum of its dual frame."""
    data = json.loads(raw)
    n = data["n"].copy()
    n[2] -= 1
    u, v, w = factors(data)
    last = length - 1
    w[:, :last] -= w[:, last:last+1]
    sides = [u, np.delete(v, last, axis=2), np.delete(w, last, axis=1)]
    live = np.logical_and.reduce([side.any((1, 2)) for side in sides])
    sides = [side[live] for side in sides]
    for axis, relations in operations:
        sides = remove(sides, axis, relations)
    return as_json(n, sides)


def combine(plan):
    @lru_cache(None)
    def block(key):
        p = (HERE / "plans" / plan["blocks"][key]).resolve()
        source = json.loads(reconstruct(p)) if p.parent == HERE / "plans" else load(p)
        return source["n"], factors(source)

    def ordered(n):
        dims, arrays = block(fmt(sorted(n)))
        return list(permute(dims, n, arrays))

    n = plan["shape"]
    arrays = compose(n, plan["rule"], lookup=ordered, dtype=object)
    for axis, relations in plan.get("eliminate", []):
        arrays = remove(arrays, axis, relations)
    return as_json(n, arrays)


def reconstruct(path):
    plan = load(path)
    if "rule" in plan:
        return combine(plan)
    seed = load(path.parent / plan["seed"])
    raw = build(plan["a"], plan["p"], plan["r"], plan["frame"], seed,
                third=plan.get("third", False), regular=plan.get("regular"))
    if "projection" in plan:
        raw = project(raw, plan["p"] + 1 - plan["r"], plan["projection"])
    return apply_operations(raw, path.parent / plan["ops"])


def replay(path):
    result = reconstruct(path)
    expected = gzip.decompress((path.parent / load(path)["file"]).read_bytes())
    if result != expected:
        raise ValueError(f"{path.stem} does not reproduce the published JSON")
    return path.stem


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("formats", nargs="*", help="format or format_count, e.g. 4x7x13_262")
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--jobs", type=int, default=1)
    args = parser.parse_args()
    if args.all == bool(args.formats) or args.jobs < 1:
        parser.error("choose --all or one or more formats and a positive job count")
    plans = sorted((HERE / "plans").glob("*.json"))
    wanted = {s.replace("×", "x") for s in args.formats}
    unknown = wanted - {key for p in plans for key in (p.stem, p.stem.split("_")[0])}
    if unknown:
        parser.error(f"unknown formats {sorted(unknown)}")
    selected = [p for p in plans if args.all or p.stem in wanted or p.stem.split("_")[0] in wanted]
    with ProcessPoolExecutor(args.jobs) as pool:
        for key in pool.map(replay, selected):
            print(key, "OK", flush=True)


if __name__ == "__main__":
    main()

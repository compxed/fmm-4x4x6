"""Rebuild integer schemes using only plans and input blocks, then compare the JSON."""

import argparse
from concurrent.futures import ProcessPoolExecutor
import csv
from functools import lru_cache
import gzip
import json
from pathlib import Path
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
if not __package__:
    sys.path.insert(0, str(ROOT))

from construction.diagonal.combine import compose, permute
from construction.diagonal.project import as_json, remove
from construction.integer_layers.layers import layers, move, prune


PLANS = json.loads((HERE / "plans.json").read_bytes())


def dims(key):
    return [int(x) for x in key.split("_")[0].split("x")]


def ordered(key, shape):
    return list(permute(dims(key), shape, build(key)))


def assemble(key):
    n = dims(key)
    plan = PLANS[key]
    children = plan["children"]

    def lookup(shape):
        # If both schemes have the same dimensions, the last matching child
        # is the inner scheme. The first is always the outer one in rule L.
        name = next(s for s in reversed(children) if dims(s) == sorted(shape))
        factors = ordered(name, shape)
        if "shift" in plan and name == children[0]:
            return move(factors, plan["shift"])
        return factors

    op, *args = plan["rule"]
    if op == "L":
        return layers(n, args, ordered(children[0], args), plan, lookup)
    if op == "K":
        shape = [x // y for x, y in zip(n, args, strict=True)]
        left = ordered(children[0], args)
        right = ordered(children[1], shape)
        return [
            np.kron(a[:, None], b[None]).reshape(-1, n[i], n[(i + 1) % 3])
            for i, (a, b) in enumerate(zip(left, right, strict=True))
        ]
    if op == "P":
        axis, pos = args
        factors = list(build(children[0]))
        factors[axis] = np.delete(factors[axis], pos, axis=1)
        factors[axis - 1] = np.delete(factors[axis - 1], pos, axis=2)
        return prune(factors)
    return compose(n, plan["rule"], lookup=lookup)


@lru_cache(maxsize=12)
def build(key):
    if key not in PLANS:
        data = json.loads(gzip.decompress((HERE / "seeds" / (key + ".json.gz")).read_bytes()))
        n = data["n"]
        return [np.asarray(data[f], dtype=np.int64).reshape(-1, n[i], n[(i + 1) % 3])
                for i, f in enumerate("uvw")]
    factors = assemble(key)
    for axis, relations in PLANS[key].get("steps", []):
        factors = remove(factors, axis, relations)
    if len(factors[0]) != int(key.split("_")[1]):
        raise ArithmeticError(f"wrong product count for {key}")
    return factors


def replay(row):
    key = row["format"] + "_" + row["products"]
    raw = as_json(dims(key), build(key))
    if raw != gzip.decompress((ROOT / row["json"]).read_bytes()):
        raise ArithmeticError(f"{key} does not reproduce the published JSON")
    return key


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("formats", nargs="*", help="one or more formats, e.g. 9x22x27")
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--jobs", type=int, default=1)
    args = parser.parse_args()
    if args.all == bool(args.formats) or args.jobs < 1:
        parser.error("choose --all or one or more formats and a positive job count")
    with (HERE / "results.csv").open() as stream:
        rows = {r["format"]: r for r in csv.DictReader(stream)}
    wanted = {s.replace("×", "x") for s in args.formats}
    if missing := wanted - rows.keys():
        parser.error(f"unknown formats {sorted(missing)}")
    selected = [r for f, r in rows.items() if args.all or f in wanted]
    with ProcessPoolExecutor(args.jobs) as pool:
        for name in pool.map(replay, selected):
            print(name, "OK", flush=True)


if __name__ == "__main__":
    main()

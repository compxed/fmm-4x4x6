"""Reconstruct selected cuts, including both terms of each block sum."""
import argparse
import csv
from fractions import Fraction
from functools import lru_cache
import gzip
import json
from math import gcd, lcm
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
if not __package__:
    sys.path.insert(0, str(ROOT))

from construction.cyclic_windows.scale import balance
from construction.window_cuts import cross


def primitive(data):
    """Extract the scalar weight and primitive integer rows of each product."""
    for i, triple in enumerate(zip(*(data[name] for name in "uvw"), strict=True)):
        weight, sides = Fraction(1), []
        for line in triple:
            h = {j: Fraction(x) for j, x in enumerate(line) if x}
            den = lcm(*(x.denominator for x in h.values()))
            nums = {j: int(den*x) for j, x in h.items()}
            g = gcd(*nums.values())
            if not g:
                raise ValueError(f"zero factor at term {i}")
            weight *= Fraction(g, den)
            sides.append({j: x//g for j, x in nums.items()})
        yield i, weight, *sides


def join(left, right):
    """Split the inner dimension. The cyclic output weights need no padding."""
    a, b, n = left["n"]
    p, c, q = right["n"]
    if (p, q) != (a, n):
        raise ValueError("incompatible shapes")
    result = {"n": [a, b+c, n], "m": left["m"]+right["m"], "u": [], "v": [], "w": []}
    for block, before, after, width in [(left, 0, c, b), (right, b, 0, c)]:
        for u, v, w in zip(block["u"], block["v"], block["w"], strict=True):
            rows = ([0]*before + u[i*width:(i+1)*width] + [0]*after for i in range(a))
            result["u"].append([x for row in rows for x in row])
            result["v"].append([0]*(n*before) + v + [0]*(n*after))
            result["w"].append(w)
    return result


@lru_cache(maxsize=4)
def reconstruct(key):
    plan = json.loads((HERE / "plans" / (key+".json")).read_bytes())
    if "sum" in plan:
        data = join(*(reconstruct(k) for k in plan["sum"]))
    elif "path" in plan:
        from construction.window_cuts import unequal
        data = json.loads(unequal.build(**plan))
    else:
        data = cross.build(**plan)
        limit = cross.bound(plan["a"], plan["b"], plan["k"], plan["S"], plan["T"])
        if data["m"] > limit:
            raise ValueError(f"{key} exceeds the bound {limit}")
        data = json.loads(balance(list(primitive(data)), data["n"])[0])
    if key != "x".join(map(str, data["n"])):
        raise ValueError(f"dimension mismatch for {key}")
    return data


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("use Python without -O")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("formats", nargs="*")
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--out", type=Path, help="write JSON copies to this directory")
    args = parser.parse_args()
    with (HERE / "results.csv").open() as f:
        manifest = {row["format"]: row for row in csv.DictReader(f)}
    if args.all == bool(args.formats):
        parser.error("choose --all or one or more formats")
    for key in manifest if args.all else args.formats:
        if key not in manifest:
            parser.error(f"unknown format {key}")
        obj = reconstruct(key)
        raw = json.dumps(obj, separators=(",", ":")).encode()
        target = ROOT / manifest[key]["json"]
        if args.out:
            args.out.mkdir(parents=True, exist_ok=True)
            (args.out / target.stem).write_bytes(raw)
        if gzip.decompress(target.read_bytes()) != raw:
            raise ValueError(f"{key} reconstruction differs")
        print(key, obj["m"], "OK", flush=True)

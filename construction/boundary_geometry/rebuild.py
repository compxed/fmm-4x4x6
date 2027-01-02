"""Reproduce the exact dense JSON coefficients from the bundled small blocks."""

import argparse
import gzip
import hashlib
import json
import math
import subprocess
from functools import lru_cache
from pathlib import Path

import proof

ROOT = Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("Run with assertions enabled")


@lru_cache(None)
def archive():
    with gzip.open(ROOT / "recipes.json.gz") as fp:
        return json.load(fp)


@lru_cache(None)
def fetch(d):
    rec = archive()["inner"][proof.fmt(d)]
    return proof.permute(proof.load(rec), rec["d"], d)


def build(k):
    plan = archive()["plans"][k]
    outer = archive()["outer"][plan["outer"]]
    terms = proof.expand(plan, outer, fetch)
    terms = proof.reduce_terms(terms, plan["eliminations"])
    assert len(terms) == plan["products"] and proof.fmt(plan["shape"]) == k, k
    data = proof.dense(proof.tup(k), terms)
    if hashlib.sha256(data).hexdigest() != plan["sha256"]:
        raise ValueError(f"{k} coefficient digest mismatch")
    return data


def verify(data, k, count, exe):
    proc = subprocess.run(
        [str(exe.resolve()), str(len(data))], input=data, stdout=subprocess.PIPE, check=True
    )
    stats = proc.stdout.decode().split()
    if stats[:2] != [k, str(count)] or stats[8:10] != [str(math.prod(proof.tup(k)) ** 2), "0"]:
        raise ValueError(f"{k} failed exact check {stats}")
    return stats


def run(k, out, checker):
    data = build(k)
    count = archive()["plans"][k]["products"]
    if checker:
        stats = verify(data, k, count, checker)
        print(k, count, stats[8], stats[9], flush=True)
    else:
        print(k, count, "digest OK", flush=True)
    if out:
        out.mkdir(parents=True, exist_ok=True)
        file = out / f"{k}_m{count}_Q.json.gz"
        file.write_bytes(gzip.compress(data, compresslevel=5, mtime=0))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "formats", nargs="*", help="sorted dimensions, e.g. 7x9x13, defaults to all"
    )
    parser.add_argument("--out", type=Path, help="directory for JSON.gz output")
    parser.add_argument("--check", type=Path, help="compiled construction/frames/exact.cpp checker")
    args = parser.parse_args()
    formats = args.formats or list(archive()["plans"])
    for k in formats:
        run(k, args.out, args.check)

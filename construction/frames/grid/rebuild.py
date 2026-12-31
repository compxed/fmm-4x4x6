"""Expand a grid plan and check the hash of the reconstructed coefficient stream."""

import csv
from functools import lru_cache
import gzip
import hashlib
import json
from pathlib import Path
import sys

import proof

ROOT = Path(__file__).resolve().parent


def rebuild(key):
    with gzip.open(ROOT / "plans.json.gz") as f:
        p = json.load(f)

    @lru_cache(None)
    def fetch(dims):
        inp = p["inner"][proof.fmt(dims)]
        return proof.permute(proof.load(inp), inp["d"], dims)

    plan = p["plans"][key]
    terms = proof.expand(plan, p["outer"][str(plan["outer"])], fetch)
    raw = proof.dense(proof.tup(key), proof.reduce_terms(terms, plan["steps"]))
    with (ROOT.parent / "results.csv").open() as f:
        row = next(r for r in csv.DictReader(f) if r["format"] == key)
    if hashlib.sha256(raw).hexdigest() != row["json_sha256"]:
        raise ArithmeticError(f"Hash mismatch for {key}")
    return raw


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit("Run python3 rebuild.py 5x11x16 > scheme.json")
    sys.stdout.buffer.write(rebuild(sys.argv[1]))

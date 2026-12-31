"""Reconstruct a published trilinear aggregation from its dimensions."""

import csv
import hashlib
import json
from pathlib import Path
import sys

from generate import square, obj
from many import apply


def rebuild(n, cuts):
    dims = (n - 2 * cuts, n, n)
    key = "x".join(map(str, dims))
    with (Path(__file__).resolve().parents[1] / "results.csv").open() as f:
        row = next((r for r in csv.DictReader(f) if r["format"] == key), None)
    if row is None or row["method"] not in ("even aggregation", "restricted aggregation"):
        raise ValueError(f"No aggregation entry for {key}")
    terms = apply(n, cuts) if cuts else square(n)
    raw = json.dumps(obj(dims, terms), separators=(",", ":")).encode()
    if hashlib.sha256(raw).hexdigest() != row["json_sha256"]:
        raise ArithmeticError(f"Hash mismatch for {key}")
    return raw


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) not in (2, 3):
        raise SystemExit("Run python3 rebuild.py N [cuts] > scheme.json")
    sys.stdout.buffer.write(rebuild(int(sys.argv[1]), int(sys.argv[2]) if len(sys.argv) == 3 else 0))

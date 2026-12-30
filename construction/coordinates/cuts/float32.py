"""Repeat the optional one-level floating-point test. Requires NumPy."""
import argparse
import csv
from fractions import Fraction
import gzip
import json
from pathlib import Path
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]


def measure(row):
    m, k, n = map(int, row["format"].split("x"))
    count = int(row["samples"])
    rng = np.random.default_rng([20261230, m, k, n])
    a = rng.normal(size=(count, m, k)).astype("f")
    b = rng.normal(size=(count, k, n)).astype("f")
    ref = a.astype("d") @ b.astype("d")
    x, y = a.reshape(count, -1).T.copy(), b.reshape(count, -1).T.copy()
    path = REPO / row["json"]
    raw = path.read_bytes()
    data = json.loads(gzip.decompress(raw) if path.suffix == ".gz" else raw)
    values = {}
    factors = []
    for side in "uvw":
        rows = []
        for r in data[side]:
            for v in set(r):
                if v not in values:
                    values[v] = float(Fraction(v))
            rows.append(list(map(values.__getitem__, r)))
        factors.append(np.array(rows, dtype=np.float64))
    u, v, w = factors
    growth = max((np.abs(u).sum(axis=1) * np.abs(v).sum(axis=1)) @ np.abs(w))
    with np.errstate(over="ignore", invalid="ignore", under="ignore"):
        u, v, w = (mat.astype("f") for mat in factors)
        c = (w.T @ ((u @ x) * (v @ y))).T.reshape(count, n, m).transpose(0, 2, 1)
        err = np.linalg.norm(c - ref, axis=(1, 2)) / np.linalg.norm(ref, axis=(1, 2))
    finite = int(np.isfinite(err).sum())
    median, p95 = np.percentile(err, [50, 95]) if finite == count else ("inf", "inf")
    return dict(row, growth=f"{growth:.10g}", median=median, p95=p95, finite=finite)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("formats", nargs="*")
    args = parser.parse_args()
    with (HERE / "float32.csv").open(newline="") as src:
        data = list(csv.DictReader(src))
    unknown = set(args.formats) - {r["format"] for r in data}
    if unknown:
        parser.error(f"Unknown formats {sorted(unknown)}")
    writer = csv.DictWriter(sys.stdout, fieldnames=data[0], lineterminator="\n")
    writer.writeheader()
    for r in data:
        if not args.formats or r["format"] in args.formats:
            writer.writerow(measure(r))
            sys.stdout.flush()


if __name__ == "__main__":
    main()

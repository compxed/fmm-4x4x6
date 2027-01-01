"""Write a 5x5xn, 6x6xn or 8x8xn tensor as dense MMC JSON, with optional gzip."""

import argparse
import csv
import gzip
import json
from pathlib import Path
from functools import lru_cache

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
INDEX = {}
for table in ("results.csv", "bases.csv"):
    with (HERE / table).open() as f:
        for record in csv.DictReader(f):
            key = record["format"]
            if key in INDEX:
                raise ValueError(f"duplicate format {key}")
            INDEX[key] = record
COSTS = {5: (34, 23), 6: (47, 33), 8: (79, 56)}


def direct(d, n):
    stage, extra = COSTS[d]
    return stage * (n // 2) + extra * (n % 2)


def layout(d, n):
    """Return repeated block width, number of copies, last width, total cost."""
    start = 2 * (d + 1)
    if n < start:
        raise ValueError(f"width must be at least {start}")
    unit = 12 if d == 6 else start
    ucost = 280 if d == 6 else direct(d, unit)
    if d == 6 and n % 12 == 0:
        return 12, n // 12 - 1, 12, 280 * (n // 12)
    repeat, shift = divmod(n - start, unit)
    last = start + shift
    # Prefer the stored direct construction when it attains the same bound.
    if d != 6 and f"{d}x{d}x{n}" in INDEX:
        repeat, last = 0, n
    return unit, repeat, last, repeat * ucost + direct(d, last)


@lru_cache(None)
def block(d, n):
    r = 280 if (d, n) == (6, 12) else direct(d, n)
    path = ROOT / INDEX[f"{d}x{d}x{n}"]["json"]
    obj = json.loads(gzip.decompress(path.read_bytes()))
    if obj["n"] != [d, d, n] or obj["m"] != r:
        raise ValueError(path)
    return obj


def write_scheme(d, n, out):
    unit, repeat, last, r = layout(d, n)
    out.write('{"n":[%d,%d,%d],"m":%d' % (d, d, n, r))
    for key in "uvw":
        out.write(',"' + key + '":[')
        first = True
        for i in range(repeat + 1):
            width = unit if i < repeat else last
            left = unit * i
            right = n - width - left
            for row in block(d, width)[key]:
                if key == "v":
                    row = [
                        v
                        for j in range(d)
                        for v in [0] * left + row[j * width : (j + 1) * width] + [0] * right
                    ]
                elif key == "w":
                    row = [0] * (left * d) + row + [0] * (right * d)
                if not first:
                    out.write(",")
                first = False
                out.write(json.dumps(row, separators=(",", ":")))
        out.write("]")
    out.write("}")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("d", type=int, choices=list(COSTS))
    p.add_argument("width", type=int)
    p.add_argument(
        "--out", type=Path, help="new .json or .json.gz file, omit to show only the cost"
    )
    args = p.parse_args()
    unit, q, last, r = layout(args.d, args.width)
    print(f"{args.d}x{args.d}x{args.width}  {r} products  ({q} x {unit} + {last} columns)")
    if args.out:
        writer = gzip.open if args.out.suffix == ".gz" else open
        with writer(args.out, "xt", encoding="ascii") as f:
            write_scheme(args.d, args.width, f)

"""Reconstruct the dense JSON from frames, seeds and recorded operations."""

import argparse
import csv
import gzip
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
if not __package__:
    sys.path.insert(0, str(ROOT))

from construction.diagonal.assemble import build  # noqa: E402
from construction.diagonal.combine import get, RECIPES  # noqa: E402
from construction.diagonal.project import as_json  # noqa: E402


def reproduce(name):
    if name in RECIPES["derived"]:
        return as_json(list(map(int, name.split("x"))), get(name))
    return build(name)


def main():
    if not __debug__:
        raise SystemExit("Run without -O.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--all", action="store_true")
    parser.add_argument("formats", nargs="*")
    parser.add_argument("--out", type=Path, help="write uncompressed JSON here")
    args = parser.parse_args()
    if args.all == bool(args.formats):
        parser.error("choose --all or one or more formats")
    with (HERE / "results.csv").open() as f:
        files = {r["format"]: ROOT / r["json"] for r in csv.DictReader(f)}
    names = list(files) if args.all else [s.replace("×", "x") for s in args.formats]
    if set(names) - files.keys():
        parser.error(f"unknown formats {sorted(set(names) - files.keys())}")
    if args.out:
        args.out.mkdir(parents=True, exist_ok=True)
    for name in names:
        raw = reproduce(name)
        if args.out:
            (args.out / files[name].stem).write_bytes(raw)
        elif raw != gzip.decompress(files[name].read_bytes()):
            raise ValueError(f"{name} coefficient mismatch")
        print(name, "reproduced", flush=True)


if __name__ == "__main__":
    main()

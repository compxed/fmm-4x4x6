"""Reproduce the 360- and 614-product grids and the five column sums.

By default, compare all 21 files with the release. Use --out DIR to write
a separate copy. Requires Python 3.10+ and the standard library.
"""
import argparse
from pathlib import Path

from build import SEEDS, export, read
from cyclic import swap
from grid import swap_first
from node_grid import Grid


def schemes():
    base = Grid(5).scheme()
    yield base
    for width, rank in ((2, 32), (3, 47)):
        small = read(SEEDS, width, 4, 5, rank)
        yield base.append(swap(swap_first(small)))
    yield base.append(swap(read(SEEDS, 4, 4, 5, 61)))
    yield base.append(read(SEEDS, 4, 5, 5, 76))
    yield base.append(read(SEEDS, 4, 5, 6, 90))
    yield Grid(6).scheme()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, help="directory for generated files")
    args = parser.parse_args()
    count = 0
    for s in schemes():
        count += export(s, args.out)
        print(f"{s.m}x{s.k}x{s.n}  {len(s.terms)} products  TXT JSON Maple", flush=True)
    print("Wrote" if args.out else "Reproduced byte for byte:", count, "files")


if __name__ == "__main__":
    main()

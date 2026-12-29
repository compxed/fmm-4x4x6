"""Reproduce the four block sums in TXT, MMC JSON and Maple.

By default compare all twelve encodings with the repository. Use --out DIR
to write a separate copy. Only the Python 3.10+ standard library is needed.
"""
import argparse
from pathlib import Path

from build import SCHEMES, SEEDS, Scheme, export, read
from cyclic import inner, swap


def column(m, k):
    """Classical m by k matrix times a single column."""
    def unit(size, i):
        return tuple(int(h == i) for h in range(size))

    terms = [(unit(m*k, i*k+j), unit(k, j), unit(m, i))
             for i in range(m) for j in range(k)]
    return Scheme(m, k, 1, terms)


def schemes():
    # 7 + 3 inner coordinates. The second part uses widths 4 + 6 + 6.
    four = read(SEEDS, 3, 3, 4, 29)
    six = read(SEEDS, 3, 3, 6, 40)
    first = inner(read(SCHEMES, 3, 7, 16, 240), four.append(six).append(six))
    yield first

    # 9 + 16 columns. Swap the last two axes of Orly's 200-product scheme.
    top = swap(read(SEEDS, 3, 9, 10, 200)).append(first)
    yield top

    # 24 + 1 columns. The final column costs 3 * 11 products.
    bottom = read(SCHEMES, 3, 11, 24, 552).append(column(3, 11))
    yield bottom

    # Add the two partial products along the 10 + 11 inner coordinates.
    yield inner(top, bottom)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, help="directory for generated files")
    args = parser.parse_args()
    for scheme in schemes():
        export(scheme, args.out)
        print(scheme.mmc_name)

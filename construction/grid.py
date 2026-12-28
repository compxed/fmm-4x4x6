"""Reproduce the 82-product grid and its five consequences.

The default compares all 18 files with the release. Use --out DIR for a
separate copy. Python 3.10+ and the standard library suffice.
"""
import argparse
from pathlib import Path

from build import SCHEMES, SEEDS, Scheme, export, read
from cyclic import inner, swap
from grid_349 import grid


def swap_first(s):
    """Exchange axes 0 and 1 of the tensor, transposing U and swapping V,W."""
    def transpose(u):
        return tuple(u[i*s.k+j] for j in range(s.k) for i in range(s.m))

    return Scheme(s.k, s.m, s.n, [(transpose(u), w, v) for u, v, w in s.terms])


def kron(left, right):
    """Take a Kronecker product independently in each coefficient matrix."""
    def matrix(x, y, nx, ny):
        # Rows and columns both use the right index as the faster one.
        return tuple(a*b if a and b else 0
                     for i in range(0, len(x), nx)
                     for j in range(0, len(y), ny)
                     for a in x[i:i+nx] for b in y[j:j+ny])

    terms = [(matrix(u, x, left.k, right.k),
              matrix(v, y, left.n, right.n),
              matrix(w, z, left.n, right.n))
             for u, v, w in left.terms for x, y, z in right.terms]
    return Scheme(left.m*right.m, left.k*right.k, left.n*right.n, terms)


def schemes():
    base = grid()
    yield base
    small = read(SEEDS, 3, 3, 6, 40)
    interpolation = read(SCHEMES, 3, 6, 21, 273)
    cyclic = read(SCHEMES, 4, 9, 20, 480)

    # <3,9,24> via an inner split 3+6. Four width-six blocks cost 160.
    two = small.append(small)
    tail = inner(two.append(two), interpolation.append(swap(small)))
    yield swap(base).append(tail)
    yield swap(swap_first(base)).append(cyclic)

    product = kron(base, swap(small))
    yield product
    extra = read(SEEDS, 2, 9, 11, 147).append(read(SEEDS, 2, 9, 16, 213))
    yield inner(product, swap_first(extra))
    yield kron(swap_first(base), swap(small))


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

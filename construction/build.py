"""Reproduce the five dense coefficient files by exact bilinear composition.

Run from any directory. By default compare results to the distributed files.
Use --out DIR to write files instead. Only --from-signs imports SymPy.
"""
import argparse
from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCHEMES = HERE.parent / "schemes"
SEEDS = HERE / "seeds"


@dataclass
class Scheme:
    m: int
    k: int
    n: int
    terms: list

    @property
    def name(self):
        return f"{self.m}x{self.k}x{self.n}_{len(self.terms)}.txt"

    def cyclic(self):
        # Trace coordinates (U,V,W^T) rotate to (V,W^T,U).
        # In output coordinates the new third factor is U^T.
        rows = [(v, transpose(w, self.n), transpose(u, self.k))
                for u, v, w in self.terms]
        return Scheme(self.k, self.n, self.m, rows)

    def append(self, other):
        """Split B and C by columns. The two products share A."""
        if (self.m, self.k) != (other.m, other.k):
            raise ValueError("Incompatible row or inner dimensions")
        width = self.n + other.n
        terms = []
        for part, offset in [(self, 0), (other, self.n)]:
            def embed(vector):
                out = [0] * (len(vector) // part.n * width)
                for i, value in enumerate(vector):
                    row, col = divmod(i, part.n)
                    out[row * width + offset + col] = value
                return tuple(out)

            terms.extend((u, embed(v), embed(w)) for u, v, w in part.terms)
        return Scheme(self.m, self.k, width, terms)

    def square(self):
        """Tensor square. Row and column indices are paired separately."""
        rows = [(kron(u, x, self.m, self.k), kron(v, y, self.k, self.n),
                 kron(w, z, self.m, self.n))
                for (u, v, w), (x, y, z) in product(self.terms, repeat=2)]
        return Scheme(self.m**2, self.k**2, self.n**2, rows)


def transpose(vector, width):
    return tuple(value for j in range(width) for value in vector[j::width])


def kron(a, b, height, width):
    return tuple(a[i*width + j] * b[p*width + q]
                 for i in range(height) for p in range(height)
                 for j in range(width) for q in range(width))


@lru_cache(None)
def number(token):
    return Fraction(token) if "/" in token else int(token)


def read(folder, m, k, n, rank):
    path = folder / f"{m}x{k}x{n}_{rank}.txt"
    rows = []
    a, b = m*k, m*k + k*n
    for line in path.read_text(encoding="ascii").splitlines():
        row = tuple(map(number, line.split()))
        if len(row) != b + m*n:
            raise ValueError(f"{path}: wrong term width")
        rows.append((row[:a], row[a:b], row[b:]))
    if len(rows) != rank:
        raise ValueError(f"{path}: wrong term count")
    return Scheme(m, k, n, rows)


def primary(from_signs):
    if not from_signs:
        return read(SCHEMES, 4, 4, 6, 72)
    from check_446 import scheme, t, verify
    if not __debug__:
        raise RuntimeError("The symbolic check requires Python without -O.")
    family = scheme()
    verify(family)
    terms = [tuple(tuple(Fraction(str(x.subs(t, 1))) for x in matrix)
                   for matrix in term) for term in family]
    return Scheme(4, 4, 6, terms)


def schemes(from_signs):
    base = primary(from_signs)
    left = read(SEEDS, 4, 4, 10, 115)
    right = read(SEEDS, 4, 6, 16, 276)
    small = read(SEEDS, 2, 4, 5, 32)
    sixteen = base.append(left)
    yield base
    yield sixteen
    yield base.cyclic().append(right)
    yield sixteen.append(left)
    yield sixteen.cyclic().append(small.square())


def encode(s):
    return "".join(" ".join(map(str, u + v + w)) + "\n"
                   for u, v, w in s.terms).encode("ascii")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, help="directory for generated files")
    parser.add_argument("--from-signs", action="store_true",
                        help="also reconstruct the base family using SymPy")
    args = parser.parse_args()
    if args.out:
        args.out.mkdir(parents=True, exist_ok=True)
    for s in schemes(args.from_signs):
        data = encode(s)
        if args.out:
            (args.out / s.name).write_bytes(data)
            print("Wrote", s.name)
        elif (SCHEMES / s.name).read_bytes() != data:
            raise SystemExit(f"File differs: {s.name}")
        else:
            print("Identical:", s.name)


if __name__ == "__main__":
    main()

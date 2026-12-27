"""Verify every coefficient of a bilinear matrix product using only Python.

    python3 verify.py                       # the five advertised bounds
    python3 verify.py --seeds               # check the three inputs as well
    python3 verify.py schemes/4x4x6_72.txt  # one or more named files

This program imports no code from the construction and reads no metadata
from the generator. The expected dimensions and term counts are fixed here.
"""
import argparse
from fractions import Fraction
from functools import lru_cache
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
BOUNDS = ((4, 4, 6, 72), (4, 4, 16, 187), (4, 6, 20, 348),
          (4, 4, 26, 302), (4, 16, 29, 1211))
SEEDS = ((2, 4, 5, 32), (4, 4, 10, 115), (4, 6, 16, 276))


@lru_cache(maxsize=256)
def coefficient(token):
    if not re.fullmatch(r"-?(?:0|[1-9][0-9]*)(?:/[1-9][0-9]*)?", token):
        raise ValueError(f"invalid coefficient {token!r}")
    value = Fraction(token)
    d = value.denominator
    if d & (d - 1):
        raise ValueError(f"denominator is not a power of two: {token}")
    return value


def parse(path, m, k, n, rank):
    a, b, c = m*k, k*n, m*n
    terms = []
    scale = 1
    with path.open(encoding="ascii") as f:
        for index, line in enumerate(f, 1):
            fields = line.split()
            if len(fields) != a + b + c:
                raise ValueError(f"line {index}: expected {a+b+c} values, got {len(fields)}")
            factors = []
            for group in (fields[:a], fields[a:a+b], fields[a+b:]):
                entries = []
                for i, token in enumerate(group):
                    v = coefficient(token)
                    if v:
                        entries.append((i, v))
                        scale = max(scale, v.denominator)
                if not entries:
                    raise ValueError(f"line {index}: zero factor")
                factors.append(entries)
            terms.append(factors)
    if len(terms) != rank:
        raise ValueError(f"expected {rank} terms, got {len(terms)}")
    return terms, scale


def check(path, m, k, n, rank):
    terms, scale = parse(path, m, k, n, rank)
    # All denominators divide the largest one. After multiplying each
    # factor by scale, compare the accumulated tensor with scale^3 * MM.
    def integers(entries):
        return [(index, x.numerator * (scale // x.denominator))
                for index, x in entries]

    a_size, b_size, c_size = m*k, k*n, m*n
    tensor = [0] * (a_size * b_size * c_size)
    for term in terms:
        u, v, w = map(integers, term)
        for a, x in u:
            for b, y in v:
                start = (a*b_size + b)*c_size
                xy = x*y
                for c, z in w:
                    tensor[start+c] += xy*z

    # A[i,j] B[j,l] contributes to C[i,l] with coefficient one.
    # Subtract every such monomial once. All entries must now vanish,
    # including those for incompatible inner indices and wrong outputs.
    unit = scale**3
    for i in range(m):
        for j in range(k):
            for l in range(n):
                a, b, c = i*k+j, j*n+l, i*n+l
                tensor[(a*b_size + b)*c_size + c] -= unit
    for offset, error in enumerate(tensor):
        if error:
            ab, c = divmod(offset, c_size)
            a, b = divmod(ab, b_size)
            raise ValueError(f"Brent residual {Fraction(error, unit)} for "
                             f"A{divmod(a,k)} B{divmod(b,n)} in C{divmod(c,n)}")
    return len(tensor)


def filename(m, k, n, r):
    return f"{m}x{k}x{n}_{r}.txt"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="*", type=Path)
    parser.add_argument("--seeds", action="store_true", help="also check input schemes")
    args = parser.parse_args()
    known = {filename(*s): s for s in BOUNDS + SEEDS}
    files = args.files or [ROOT / "schemes" / filename(*s) for s in BOUNDS]
    if args.seeds:
        files += [ROOT / "construction" / "seeds" / filename(*s) for s in SEEDS]
    total = 0
    for path in files:
        if path.name not in known:
            parser.error(f"unexpected file name: {path.name}")
        try:
            count = check(path, *known[path.name])
        except (ValueError, OSError) as exc:
            print(f"FAIL {path}: {exc}", file=sys.stderr)
            return 1
        print(f"PASS {path.name}: {count:,} exact equations")
        total += count
    print(f"Verified {len(files)} files and {total:,} equations.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

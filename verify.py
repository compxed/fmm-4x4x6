"""Verify every coefficient of a bilinear matrix product using only Python.

    python3 verify.py                       # all three bounds, both encodings
    python3 verify.py schemes/*.json        # only MMC dense rows
    python3 verify.py --seeds               # also check the auxiliary scheme
    python3 verify.py schemes/4x4x6_72.txt  # one or more named files

This program imports no code from the construction and reads no metadata
from the generator. The expected dimensions and term counts are fixed here.
"""
import argparse
from fractions import Fraction
from functools import lru_cache
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
BOUNDS = ((4, 4, 6, 72), (4, 4, 16, 187), (4, 4, 26, 302))
SEEDS = ((4, 4, 10, 115),)


@lru_cache(maxsize=256)
def coefficient(token):
    if not re.fullmatch(r"-?(?:0|[1-9][0-9]*)(?:/[1-9][0-9]*)?", token):
        raise ValueError(f"invalid coefficient {token!r}")
    value = Fraction(token)
    d = value.denominator
    if d & (d - 1):
        raise ValueError(f"denominator is not a power of two: {token}")
    return value


def text_rows(path, a, b, c):
    with path.open(encoding="ascii") as f:
        for index, line in enumerate(f, 1):
            fields = line.split()
            if len(fields) != a + b + c:
                raise ValueError(f"line {index}: expected {a+b+c} values, got {len(fields)}")
            yield fields[:a], fields[a:a+b], fields[a+b:]


def mmc_rows(path, m, k, n, rank):
    data = json.loads(path.read_text(encoding="ascii"))
    if (not isinstance(data, dict) or data.get("n") != [m, k, n]
            or any(type(x) is not int for x in data["n"])
            or type(data.get("m")) is not int or data["m"] != rank):
        raise ValueError("unexpected MMC dimensions or rank")
    for key, width in (("u", m*k), ("v", k*n), ("w", m*n)):
        rows = data.get(key)
        if not isinstance(rows, list) or len(rows) != rank:
            raise ValueError(f"{key}: expected {rank} rows")
        for i, row in enumerate(rows):
            if not isinstance(row, list) or len(row) != width:
                raise ValueError(f"{key}[{i}]: expected {width} entries")
            for x in row:
                if type(x) is not int and not (isinstance(x, str) and "/" in x):
                    raise ValueError(f"{key}[{i}]: expected integer or fraction string")
    yield from zip(data["u"], data["v"], data["w"])


def parse(path, m, k, n, rank):
    rows = (mmc_rows(path, m, k, n, rank) if path.suffix == ".json"
            else text_rows(path, m*k, k*n, m*n))
    terms = []
    scale = 1
    for index, groups in enumerate(rows, 1):
        factors = []
        for group in groups:
            entries = []
            for i, token in enumerate(group):
                v = coefficient(str(token))
                if v:
                    entries.append((i, v))
                    scale = max(scale, v.denominator)
            if not entries:
                raise ValueError(f"term {index}: zero factor")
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
    column_major = path.suffix == ".json"
    for i in range(m):
        for j in range(k):
            for l in range(n):
                a, b = i*k+j, j*n+l
                c = l*m+i if column_major else i*n+l
                tensor[(a*b_size + b)*c_size + c] -= unit
    for offset, error in enumerate(tensor):
        if error:
            ab, c = divmod(offset, c_size)
            a, b = divmod(ab, b_size)
            ij = divmod(c, m)[::-1] if column_major else divmod(c, n)
            raise ValueError(f"Brent residual {Fraction(error, unit)} for "
                             f"A{divmod(a,k)} B{divmod(b,n)} in C{ij}")
    return len(tensor)


def filename(m, k, n, r):
    return f"{m}x{k}x{n}_{r}.txt"


def mmc_filename(m, k, n, r):
    return f"{m}x{k}x{n}_m{r}_Q.json"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="*", type=Path)
    parser.add_argument("--seeds", action="store_true", help="also check input schemes")
    args = parser.parse_args()
    known = {name(*s): s for s in BOUNDS for name in (filename, mmc_filename)}
    files = args.files or [ROOT / "schemes" / name for name in known]
    known.update({filename(*s): s for s in SEEDS})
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

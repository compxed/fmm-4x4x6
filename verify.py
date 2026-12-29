"""Verify every coefficient of a bilinear matrix product using only Python.

    python3 verify.py                       # all published coefficients
    python3 verify.py schemes/*.json        # only MMC dense rows
    python3 verify.py --nodes              # 4x5x25, its five sums and 4x6x36
    python3 verify.py --grid               # 3x4x9 and its five consequences
    python3 verify.py --interpolation       # only the 12 interpolation and restriction schemes
    python3 verify.py --cyclic              # all cyclic schemes, restrictions and sums
    python3 verify.py --restrictions        # 16 structured restrictions and one sum
    python3 verify.py --large               # seven cyclic schemes with n > 32
    python3 verify.py --seeds               # also check the thirteen auxiliary schemes
    python3 verify.py schemes/4x4x6_72.txt  # one or more named files

This program imports no code from the construction and reads no metadata
from the generator. The expected dimensions and term counts are fixed here.
"""
import argparse
from fractions import Fraction
from functools import lru_cache
import json
from math import lcm, prod
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
TRIANGLES = ((4, 4, 6, 72), (4, 4, 16, 187), (4, 4, 26, 302))
# Fixed specifications (m, k, n, products) and expected least common
# denominators, independent of all file headers and of the MMC index.
NODES = {
    (4, 5, 25, 360): 230400,
    (4, 5, 27, 392): 230400,
    (4, 5, 28, 407): 230400,
    (4, 5, 29, 421): 230400,
    (4, 5, 30, 436): 230400,
    (4, 5, 31, 450): 230400,
    (4, 6, 36, 614): 11059200,
}
GRID = {
    (3, 4, 9, 82): 144,
    (3, 9, 28, 555): 43200,
    (4, 9, 23, 562): 144,
    (9, 24, 27, 3280): 144,
    (9, 26, 27, 3640): 144,
    (12, 18, 27, 3280): 1152,
}
INTERPOLATION = {
    (3, 4, 10, 90): 144,
    (3, 5, 15, 165): 2160,
    (3, 6, 20, 265): 43200,
    (3, 6, 21, 273): 43200,
    (3, 7, 27, 411): 1512000,
    (3, 7, 28, 420): 1512000,
    (3, 8, 32, 566): 21168000,
    (4, 5, 32, 463): 259200,
    (6, 6, 6, 151): 216,
    (6, 10, 10, 395): 8640,
    (6, 15, 15, 855): 1036800,
    (10, 10, 20, 1220): 1036800,
}
LARGE = (
    (3, 6, 56, 728), (4, 5, 60, 840), (4, 6, 70, 1155),
    (4, 7, 80, 1520), (5, 6, 84, 1680), (5, 7, 48, 1104),
    (6, 7, 112, 3024),
)
CYCLIC_BASE = (
    (3, 5, 24, 264), (3, 7, 16, 240), (3, 11, 24, 552), (3, 15, 32, 992),
    (4, 9, 20, 480), (4, 14, 30, 1095), (5, 11, 24, 840), (6, 6, 14, 329),
    (6, 13, 28, 1344), (7, 7, 16, 496), (7, 15, 32, 2016), (8, 8, 18, 711),
    (9, 9, 20, 980), (10, 10, 22, 1309), (11, 11, 24, 1704),
    (13, 13, 28, 2716), (14, 14, 30, 3345),
) + LARGE
COLUMN_CUTS = (
    (3, 11, 23, 549), (3, 15, 31, 989), (5, 11, 23, 837),
    (7, 7, 15, 493), (13, 13, 27, 2713),
)
STRUCTURED_CUTS = (
    (3, 8, 17, 298), (3, 10, 23, 501), (3, 14, 31, 925),
    (4, 8, 19, 426), (4, 10, 21, 573), (5, 6, 13, 274),
    (5, 10, 23, 763), (5, 12, 25, 976), (5, 13, 26, 1122),
    (6, 7, 15, 425), (7, 8, 17, 622), (7, 14, 31, 1881),
    (9, 10, 21, 1178), (10, 11, 23, 1549), (11, 11, 23, 1700),
    (13, 14, 29, 3106),
)
COLUMN_SUM = (3, 8, 31, 548)
RESTRICTIONS = STRUCTURED_CUTS + (COLUMN_SUM,)
SUMS = {(3, 7, 25, 381): 1, (3, 7, 26, 397): 8, COLUMN_SUM: 64}
CYCLIC = CYCLIC_BASE + COLUMN_CUTS + STRUCTURED_CUTS + tuple(SUMS)
TERNARY = frozenset(CYCLIC_BASE + COLUMN_CUTS + STRUCTURED_CUTS + ((3, 7, 25, 381),))
BOUNDS = TRIANGLES + tuple(INTERPOLATION) + CYCLIC + tuple(GRID) + tuple(NODES)
SEEDS = {
    (2, 4, 5, 32): 2, (3, 4, 5, 47): 1, (4, 4, 5, 61): 1,
    (4, 5, 5, 76): 1, (4, 5, 6, 90): 1,
    (4, 4, 10, 115): 1, (3, 3, 6, 40): 8, (3, 4, 6, 54): 1,
    (3, 4, 7, 63): 2, (3, 7, 9, 141): 1, (3, 8, 14, 250): 64,
    (2, 9, 11, 147): 1, (2, 9, 16, 213): 3,
}
DENOMINATORS = {**dict.fromkeys(TRIANGLES, 4), **INTERPOLATION, **GRID, **NODES, **SEEDS,
                **dict.fromkeys(TERNARY, 1), **SUMS}


@lru_cache(maxsize=16384)
def coefficient(token):
    if not re.fullmatch(r"-?(?:0|[1-9][0-9]*)(?:/[1-9][0-9]*)?", token):
        raise ValueError(f"invalid coefficient {token!r}")
    return Fraction(token)


def text_rows(path, a, b, c):
    with path.open(encoding="ascii") as f:
        for index, line in enumerate(f, 1):
            fields = line.split()
            if len(fields) != a + b + c:
                raise ValueError(f"line {index}: expected {a+b+c} values, got {len(fields)}")
            yield fields[:a], fields[a:a+b], fields[a+b:]


def no_duplicate_keys(pairs):
    data = dict(pairs)
    if len(data) != len(pairs):
        raise ValueError("duplicate key in JSON")
    return data


def mmc_rows(path, m, k, n, rank):
    data = json.loads(path.read_text(encoding="ascii"), object_pairs_hook=no_duplicate_keys)
    if (not isinstance(data, dict) or data.get("n") != [m, k, n]
            or any(type(x) is not int for x in data["n"])
            or type(data.get("m")) is not int or data["m"] != rank
            or data.get("z2", False) is not False):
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


def maple_rows(path, m, k, n, rank):
    """Parse only the literal Maple export. Never evaluate Maple expressions."""
    lines = path.read_text(encoding="ascii").splitlines()
    shapes = [(m, k), (k, n), (n, m)]
    if len(lines) != 5:
        raise ValueError("unexpected Maple file structure")
    for line, label, (a, b) in zip(lines[:3], "ABC", shapes):
        rows = [",".join(f"{label}_{i+1}_{j+1}" for j in range(b)) for i in range(a)]
        if line != f"{label}:=Matrix({a}, {b}, [[" + "],[".join(rows) + "]]):":
            raise ValueError(f"invalid declaration of {label}")
    check_line = (
        "map(expand,A.B-add(LinearAlgebra:-Trace(LinearAlgebra:-Transpose(op([1,i,1,1],Tensor)).A)"
        "*LinearAlgebra:-Trace(LinearAlgebra:-Transpose(op([1,i,1,2],Tensor)).B)"
        f"*LinearAlgebra:-Transpose(op([1,i,1,3],Tensor)),i=1..{rank}));")
    if lines[-1] != check_line:
        raise ValueError("invalid Maple check line")
    prefix, suffix = "Tensor:=TriadSet([Triad([Matrix(", "])]):"
    expr = lines[3]
    if not expr.startswith(prefix) or not expr.endswith(suffix):
        raise ValueError("expected Maple tensor")
    for item in expr[len(prefix):-len(suffix)].split("]), Triad([Matrix("):
        factors = []
        for matrix, (a, b) in zip(item.split(", Matrix("), shapes, strict=True):
            start = f"{a}, {b}, [["
            if not matrix.startswith(start) or not matrix.endswith("]])"):
                raise ValueError("invalid Maple matrix")
            rows = [row.split(",") for row in matrix[len(start):-3].split("],[")]
            if len(rows) != a or any(len(row) != b for row in rows):
                raise ValueError("wrong Maple matrix shape")
            factors.append([token for row in rows for token in row])
        # The third Maple matrix is W transposed. Its row order thus
        # coincides with the MMC column-major encoding of W.
        yield factors


def parse(path, m, k, n, rank):
    if path.suffix == ".json":
        rows = mmc_rows(path, m, k, n, rank)
    elif path.suffix == ".mpl":
        rows = maple_rows(path, m, k, n, rank)
    else:
        rows = text_rows(path, m*k, k*n, m*n)
    terms = []
    scales = [1, 1, 1]
    for index, groups in enumerate(rows, 1):
        factors = []
        for h, group in enumerate(groups):
            entries = []
            for i, token in enumerate(group):
                if token == 0 or token == "0":
                    continue
                v = coefficient(str(token))
                if v:
                    entries.append((i, v))
                    scales[h] = lcm(scales[h], v.denominator)
            if not entries:
                raise ValueError(f"term {index}: zero factor")
            factors.append(entries)
        terms.append(factors)
    if len(terms) != rank:
        raise ValueError(f"expected {rank} terms, got {len(terms)}")
    spec = (m, k, n, rank)
    if spec in TERNARY and any(abs(x) != 1 for term in terms for row in term for _, x in row):
        raise ValueError("coefficient outside the ternary class ZT")
    expected = DENOMINATORS[spec]
    if lcm(*scales) != expected:
        raise ValueError(f"expected common denominator {expected}, got {lcm(*scales)}")
    return terms, scales


def check(path, m, k, n, rank):
    terms, scales = parse(path, m, k, n, rank)

    def integers(entries, scale):
        return [(index, x.numerator * (scale // x.denominator))
                for index, x in entries]

    # Slice at A = E_ij. The target map B -> C copies row j to row i,
    # with zeroes in every other row. Work with arbitrary-precision integers.
    a_size, b_size, c_size = m*k, k*n, m*n
    slices = [[] for _ in range(a_size)]
    for term in terms:
        u, v, w = map(integers, term, scales)
        for a, x in u:
            slices[a].append((x, v, w))

    unit = prod(scales)
    column_major = path.suffix in (".json", ".mpl")
    for a, blocks in enumerate(slices):
        tensor = [0] * (b_size * c_size)
        i, j = divmod(a, k)
        for x, v, w in blocks:
            for b, y in v:
                start = b*c_size
                xy = x*y
                for c, z in w:
                    tensor[start+c] += xy*z
        for ell in range(n):
            c = ell*m+i if column_major else i*n+ell
            tensor[(j*n+ell)*c_size+c] -= unit
        if any(tensor):
            offset = next(t for t, val in enumerate(tensor) if val)
            b, c = divmod(offset, c_size)
            ij = divmod(c, m)[::-1] if column_major else divmod(c, n)
            raise ValueError(f"Brent residual {Fraction(tensor[offset], unit)} for "
                             f"A{(i, j)} B{divmod(b,n)} in C{ij}")
    return a_size*b_size*c_size


def filename(m, k, n, r):
    return f"{m}x{k}x{n}_{r}.txt"


def mmc_filename(m, k, n, r):
    cls = "ZT" if (m, k, n, r) in TERNARY else "Q"
    return f"{m}x{k}x{n}_m{r}_{cls}.json"


def maple_filename(m, k, n, r):
    return f"{m}x{k}x{n}_rank{r}_tensor.mpl"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="*", type=Path)
    parser.add_argument("--seeds", action="store_true", help="also check input schemes")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--nodes", dest="group", action="store_const", const=NODES,
                       help="check the two node grids (360 and 614 products) and five sums")
    group.add_argument("--grid", dest="group", action="store_const", const=GRID,
                       help="check the 82-product grid scheme and its five consequences")
    group.add_argument("--interpolation", dest="group", action="store_const", const=INTERPOLATION,
                       help="check the 12 interpolation and restriction schemes")
    group.add_argument("--cyclic", dest="group", action="store_const", const=CYCLIC,
                       help="check 24 cyclic schemes, 21 restrictions and 3 sums")
    group.add_argument("--restrictions", dest="group", action="store_const", const=RESTRICTIONS,
                       help="check 16 structured restrictions and the 548-product sum")
    group.add_argument("--large", dest="group", action="store_const", const=LARGE,
                       help="check the seven cyclic schemes with final dimension above 32")
    args = parser.parse_args()
    if args.group and (args.files or args.seeds):
        parser.error("group options select their own files")
    specs = args.group or BOUNDS
    known = {}
    files = []
    for spec in specs:
        for folder, formatter in (("schemes", filename), ("schemes", mmc_filename),
                                  ("catalogue/maple", maple_filename)):
            name = formatter(*spec)
            known[name] = spec
            files.append(ROOT / folder / name)
    files = args.files or files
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

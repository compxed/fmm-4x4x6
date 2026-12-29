"""Verify every coefficient of a bilinear matrix product using exact arithmetic.

    python3 verify.py                       # all published coefficients
    python3 verify.py --kernel ./kernel --jobs 3  # optional C++ acceleration
    python3 verify.py schemes/*.json        # only MMC dense rows
    python3 verify.py --nodes              # 4x5x25, its five sums and 4x6x36
    python3 verify.py --block-sums         # four sums with first dimension 3
    python3 verify.py --grouped           # 33 grouped products and three sums
    python3 verify.py --shortened         # shortened blocks and three sums
    python3 verify.py --grid               # 3x4x9 and its 62 consequences
    python3 verify.py --interpolation       # only the 12 interpolation and restriction schemes
    python3 verify.py --cyclic              # all cyclic schemes, restrictions and sums
    python3 verify.py --restrictions        # 16 structured restrictions and one sum
    python3 verify.py --large               # seven cyclic schemes with n > 32
    python3 verify.py --seeds               # also check the 66 auxiliary schemes
    python3 verify.py schemes/4x4x6_72.txt  # one or more named files

This program imports no code from the construction and reads no metadata
from the generator. The expected dimensions and term counts are fixed here.
"""
import argparse
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction
from functools import lru_cache
import json
from math import lcm, prod
from pathlib import Path
import re
import struct
import subprocess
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
BLOCK_SUMS = {
    (3, 10, 16, 349): 8,
    (3, 10, 25, 549): 64,
    (3, 11, 25, 585): 1,
    (3, 21, 25, 1134): 64,
}
GROUPED = {
    (8, 9, 22, 989): 8,
    (8, 9, 23, 1020): 8,
    (8, 9, 25, 1110): 8,
    (8, 10, 23, 1163): 8,
    (8, 13, 17, 1122): 8,
    (8, 13, 18, 1158): 8,
    (8, 13, 19, 1251): 8,
    (8, 13, 20, 1307): 2,
    (8, 14, 18, 1254): 8,
    (8, 14, 23, 1603): 2,
    (8, 14, 24, 1645): 1,
    (8, 14, 28, 1916): 2,
    (8, 15, 17, 1275): 2,
    (8, 15, 19, 1422): 2,
    (8, 15, 22, 1622): 1,
    (8, 15, 23, 1683): 1,
    (8, 15, 25, 1815): 1,
    (8, 16, 17, 1346): 2,
    (8, 16, 23, 1802): 2,
    (8, 16, 27, 2070): 468720,
    (8, 17, 20, 1664): 1,
    (8, 17, 21, 1740): 2,
    (8, 17, 23, 1915): 8,
    (8, 17, 27, 2226): 468720,
    (8, 17, 28, 2295): 8,
    (8, 18, 22, 1911): 8,
    (8, 19, 20, 1847): 1,
    (8, 19, 32, 2915): 2,
    (8, 21, 21, 2130): 8,
    (8, 21, 28, 2790): 1,
    (8, 21, 32, 3165): 2,
    (8, 24, 27, 3045): 40,
    (8, 25, 27, 3201): 120,
    (16, 17, 24, 3731): 50400,
    (19, 20, 28, 5761): 311040,
    (21, 21, 28, 6592): 5820416,
}
SHORTENED = {
    (5, 28, 30, 2660): 16,
    (7, 9, 27, 1098): 468720,
    (7, 12, 27, 1416): 2812320,
    (7, 16, 27, 1888): 2812320,
    (7, 27, 27, 3117): 468720,
    (8, 11, 27, 1464): 2812320,
    (9, 23, 27, 3172): 1874880,
    (9, 24, 25, 3068): 3749760,
    (9, 24, 26, 3140): 3749760,
    (9, 25, 26, 3374): 3749760,
    (9, 26, 26, 3487): 3749760,
    (9, 26, 32, 4298): 3749760,
    (11, 18, 27, 3130): 1874880,
    (12, 17, 27, 3144): 1874880,
    (12, 18, 25, 3068): 1874880,
    (12, 18, 26, 3140): 1874880,
    (13, 14, 32, 3403): 1,
    (14, 14, 31, 3463): 1,
    (16, 18, 20, 3294): 2,
    (16, 18, 26, 4230): 468720,
    (16, 24, 29, 6078): 12960,
}
GRID = {
    (3, 4, 9, 80): 468720,
    (3, 4, 11, 100): 468720,
    (3, 4, 15, 134): 468720,
    (3, 4, 16, 143): 468720,
    (3, 4, 19, 170): 468720,
    (3, 4, 21, 188): 468720,
    (3, 4, 22, 197): 468720,
    (3, 4, 23, 206): 468720,
    (3, 8, 9, 160): 468720,
    (3, 8, 26, 458): 468720,
    (3, 9, 9, 182): 468720,
    (3, 9, 11, 221): 468720,
    (3, 9, 15, 299): 468720,
    (3, 9, 19, 379): 468720,
    (3, 9, 28, 553): 9374400,
    (3, 9, 32, 633): 9374400,
    (3, 10, 21, 461): 9374400,
    (3, 11, 16, 383): 468720,
    (3, 11, 19, 459): 468720,
    (3, 11, 22, 531): 468720,
    (3, 11, 28, 652): 468720,
    (3, 14, 15, 464): 468720,
    (3, 15, 23, 755): 468720,
    (3, 15, 28, 900): 468720,
    (3, 16, 18, 623): 468720,
    (3, 16, 25, 863): 468720,
    (3, 16, 28, 959): 468720,
    (3, 18, 19, 743): 468720,
    (3, 18, 20, 783): 468720,
    (3, 18, 22, 863): 468720,
    (3, 18, 23, 898): 468720,
    (3, 18, 28, 1072): 46872000,
    (3, 18, 31, 1192): 46872000,
    (3, 19, 26, 1065): 468720,
    (3, 19, 28, 1146): 468720,
    (3, 20, 21, 908): 468720,
    (3, 22, 28, 1301): 468720,
    (3, 23, 28, 1379): 46872000,
    (3, 24, 32, 1625): 9374400,
    (4, 7, 9, 184): 2812320,
    (4, 7, 17, 345): 2812320,
    (4, 9, 23, 560): 468720,
    (4, 9, 27, 664): 2812320,
    (4, 15, 23, 902): 468720,
    (4, 19, 27, 1318): 468720,
    (4, 21, 27, 1437): 668863440,
    (8, 9, 27, 1200): 468720,
    (9, 11, 27, 1621): 468720,
    (9, 24, 27, 3200): 3749760,
    (9, 24, 29, 3520): 79483662720,
    (9, 25, 27, 3443): 3749760,
    (9, 26, 27, 3560): 3749760,
    (9, 27, 27, 3736): 18748800,
    (9, 27, 29, 4018): 3749760,
    (9, 27, 32, 4400): 3749760,
    (12, 18, 27, 3200): 1874880,
    (12, 18, 29, 3515): 6413964480,
    (12, 20, 27, 3668): 1874880,
    (14, 18, 27, 3884): 94806319256113359948480,
    (16, 18, 27, 4320): 468720,
    (16, 21, 27, 5040): 937440,
    (16, 27, 27, 6400): 3543523200,
    (21, 27, 27, 8248): 8358117546240,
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
TERNARY = TERNARY.union({(3, 11, 25, 585), (13, 14, 32, 3403), (14, 14, 31, 3463)})
BOUNDS = (TRIANGLES + tuple(INTERPOLATION) + CYCLIC + tuple(GRID) + tuple(NODES)
          + tuple(SHORTENED) + tuple(GROUPED) + tuple(BLOCK_SUMS))
SEEDS = {
    (3, 3, 4, 29): 1,
    (3, 9, 10, 200): 64,
    (16, 16, 17, 2385): 50400,
    (19, 20, 20, 3914): 311040,
    (20, 21, 21, 4462): 5820416,
    (2, 3, 5, 25): 1,
    (2, 4, 7, 45): 1,
    (2, 4, 8, 51): 1,
    (2, 4, 9, 58): 1,
    (2, 5, 5, 40): 1,
    (2, 5, 6, 47): 1,
    (2, 5, 7, 55): 1,
    (2, 5, 9, 71): 1,
    (2, 6, 6, 56): 1,
    (2, 6, 8, 74): 1,
    (2, 6, 9, 83): 10,
    (2, 7, 7, 75): 1,
    (2, 7, 8, 85): 1,
    (2, 7, 9, 96): 3,
    (3, 3, 7, 49): 1,
    (3, 4, 8, 73): 1,
    (3, 5, 5, 58): 1,
    (3, 5, 7, 79): 1,
    (3, 7, 7, 111): 1,
    (2, 4, 6, 39): 1,
    (2, 6, 7, 65): 1,
    (2, 8, 9, 108): 2,
    (2, 9, 10, 134): 2,
    (3, 3, 5, 36): 1,
    (3, 4, 8, 75): 9,
    (2, 3, 3, 15): 1,
    (2, 3, 4, 20): 1,
    (2, 3, 11, 55): 1,
    (2, 9, 24, 320): 6783040,
    (2, 11, 12, 193): 2,
    (2, 12, 16, 275): 1,
    (2, 12, 18, 315): 212102,
    (2, 18, 27, 684): 6270259210060407404,
    (3, 3, 9, 63): 1,
    (3, 3, 11, 76): 1,
    (3, 4, 11, 104): 1,
    (3, 5, 6, 68): 1,
    (3, 5, 9, 102): 1,
    (4, 4, 9, 104): 12960,
    (4, 7, 8, 161): 1,
    (4, 15, 20, 768): 8,
    (4, 19, 24, 1148): 1,
    (4, 21, 23, 1211): 497,
    (4, 21, 24, 1249): 1427,
    (5, 9, 24, 716): 64,
    (21, 23, 23, 5600): 25344,
    (2, 4, 5, 32): 2, (3, 4, 5, 47): 1, (4, 4, 5, 61): 1,
    (4, 5, 5, 76): 1, (4, 5, 6, 90): 1,
    (4, 4, 10, 115): 1, (3, 3, 6, 40): 8, (3, 4, 6, 54): 1,
    (3, 4, 7, 63): 2, (3, 7, 9, 141): 1, (3, 8, 14, 250): 64,
    (2, 9, 11, 147): 1, (2, 9, 16, 213): 3,
}
# Two additional encodings have the same dimensions and product counts as
# existing seeds but different coefficients and denominators.
SEED_VARIANTS = {
    "3x4x8_75_ZT.txt": ((3, 4, 8, 75), 1),
    "3x4x8_73_Lille.txt": ((3, 4, 8, 73), 784485),
}
DENOMINATORS = {**dict.fromkeys(TRIANGLES, 4), **INTERPOLATION, **GRID, **NODES, **SHORTENED, **GROUPED,
                **BLOCK_SUMS, **SEEDS, **dict.fromkeys(TERNARY, 1), **SUMS}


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
    ternary = spec in TERNARY or path.name == "3x4x8_75_ZT.txt"
    if ternary and any(abs(x) != 1 for term in terms for row in term for _, x in row):
        raise ValueError("coefficient outside the ternary class ZT")
    expected = DENOMINATORS[spec]
    if path.name in SEED_VARIANTS:
        variant_spec, expected = SEED_VARIANTS[path.name]
        if spec != variant_spec:
            raise ValueError("unexpected variant dimensions or rank")
    if lcm(*scales) != expected:
        raise ValueError(f"expected common denominator {expected}, got {lcm(*scales)}")
    return terms, scales


def accelerated_check(kernel, terms, m, k, n, column_major):
    """Clear denominators per term, then bound the absolute residual.

    A zero residue modulo a power of two greater than this bound implies
    equality over the integers. No inversion modulo a power of two is used.
    """
    if sys.byteorder != "little":
        raise ValueError("the optional C++ verifier requires a little-endian host")
    denominators = []
    maxima = []
    for term in terms:
        scales = [lcm(*(x.denominator for _, x in row)) for row in term]
        denominators.append(prod(scales))
        maxima.append(prod(max(abs(x.numerator)*(d//x.denominator) for _, x in row)
                           for row, d in zip(term, scales)))
    unit = lcm(*denominators)
    bound = unit + sum(h*(unit//d) for h, d in zip(maxima, denominators))
    bits = 64 if bound < 2**64 else 128
    if bound >= 2**bits:
        raise ValueError("bound too large for kernel, run without --kernel")
    mask = 2**bits - 1
    buf = bytearray(struct.pack("<5I", m, k, n, len(terms), bits))
    buf.extend(unit.to_bytes(bits//8, "little"))
    for term, den in zip(terms, denominators):
        for f, row in enumerate(term):
            scale = lcm(*(x.denominator for _, x in row))
            if f == 0:
                scale *= unit//den
            buf.extend(struct.pack("<I", len(row)))
            for i, x in row:
                if f == 2 and not column_major:
                    i = (i % n)*m + i//n
                val = x.numerator*(scale//x.denominator)
                buf.extend(struct.pack("<I", i))
                buf.extend((val & mask).to_bytes(bits//8, "little"))
    result = subprocess.run([kernel], input=buf, stderr=subprocess.PIPE)
    if result.returncode:
        raise ValueError("kernel rejected input: " + result.stderr.decode(errors="replace").strip())
    return (m*k*n)**2


def check(path, m, k, n, rank, *, kernel=None):
    terms, scales = parse(path, m, k, n, rank)
    if kernel:
        return accelerated_check(kernel, terms, m, k, n, path.suffix in (".json", ".mpl"))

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
    spec = m, k, n, r
    cls = "ZT" if spec in TERNARY else "Z" if DENOMINATORS[spec] == 1 else "Q"
    return f"{m}x{k}x{n}_m{r}_{cls}.json"


def maple_filename(m, k, n, r):
    return f"{m}x{k}x{n}_rank{r}_tensor.mpl"


def check_file(task):
    path, spec, kernel = task
    try:
        return path, check(path, *spec, kernel=kernel)
    except (ValueError, OSError) as exc:
        raise ValueError(f"{path}: {exc}") from exc


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="*", type=Path)
    parser.add_argument("--seeds", action="store_true", help="also check input schemes")
    parser.add_argument("--kernel", type=Path, help="path to the optional compiled verify_kernel.cpp")
    parser.add_argument("--jobs", type=int, default=1, help="number of files to verify concurrently")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--nodes", dest="group", action="store_const", const=NODES,
                       help="check the two node grids (360 and 614 products) and five sums")
    group.add_argument("--block-sums", dest="group", action="store_const", const=BLOCK_SUMS,
                       help="check the four block sums of 349, 549, 585 and 1134 products")
    group.add_argument("--grouped", dest="group", action="store_const", const=GROUPED,
                       help="check the 33 grouped products and their three sums")
    group.add_argument("--shortened", dest="group", action="store_const", const=SHORTENED,
                       help="check the 18 shortened block constructions and three sums")
    group.add_argument("--grid", dest="group", action="store_const", const=GRID,
                       help="check the 80-product grid and its 62 consequences")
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
    known.update({name: spec for name, (spec, _) in SEED_VARIANTS.items()})
    if args.seeds:
        seed_dir = ROOT / "construction" / "seeds"
        files += [seed_dir / filename(*s) for s in SEEDS]
        files += [seed_dir / name for name in SEED_VARIANTS]
    if args.jobs < 1:
        parser.error("--jobs must be positive")
    kernel = args.kernel.resolve() if args.kernel else None
    tasks = []
    for path in files:
        if path.name not in known:
            parser.error(f"unexpected file name: {path.name}")
        tasks.append((path, known[path.name], kernel))
    total = 0
    pool = ProcessPoolExecutor(max_workers=args.jobs) if args.jobs > 1 else None
    try:
        results = pool.map(check_file, tasks) if pool else map(check_file, tasks)
        for path, count in results:
            print(f"PASS {path.name}: {count:,} exact equations", flush=True)
            total += count
    except ValueError as exc:
        print(f"FAIL {exc}", file=sys.stderr)
        return 1
    finally:
        if pool:
            pool.shutdown(cancel_futures=True)
    print(f"Verified {len(files)} files and {total:,} equations.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

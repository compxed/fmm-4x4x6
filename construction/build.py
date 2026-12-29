"""Reproduce the three triangle schemes as text, MMC JSON and Maple.

Run from any directory. By default compare results to the distributed files.
Use --out DIR to write files instead. Only --from-signs imports SymPy.
"""
import argparse
from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
import json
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

    @property
    def mmc_name(self):
        ternary = all(x in (-1, 0, 1) for t in self.terms for row in t for x in row)
        integral = ternary or all(x.denominator == 1 for t in self.terms for row in t for x in row)
        cls = "ZT" if ternary else "Z" if integral else "Q"
        return f"{self.m}x{self.k}x{self.n}_m{len(self.terms)}_{cls}.json"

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


@lru_cache(None)
def number(token):
    return Fraction(token) if "/" in token else int(token)


def read(folder, m, k, n, rank, *, variant=""):
    suffix = f"_{variant}" if variant else ""
    path = folder / f"{m}x{k}x{n}_{rank}{suffix}.txt"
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
    ten = read(SEEDS, 4, 4, 10, 115)
    sixteen = base.append(ten)
    yield base
    yield sixteen
    yield sixteen.append(ten)


def encode(s):
    return "".join(" ".join(map(str, u + v + w)) + "\n"
                   for u, v, w in s.terms).encode("ascii")


def encode_mmc(s):
    """Keep A and B row-major. MMC stores C in column-major order."""
    def row(values):
        entries = [int(x) if x.denominator == 1 else str(x) for x in values]
        return json.dumps(entries, separators=(",", ":"))

    def matrix(rows):
        return "[\n    " + ",\n    ".join(map(row, rows)) + "\n  ]"

    u, v, w = zip(*s.terms)
    columns = ([x for j in range(s.n) for x in r[j::s.n]] for r in w)
    fields = [f'"n": [{s.m}, {s.k}, {s.n}]', f'"m": {len(s.terms)}',
              f'"u": {matrix(u)}', f'"v": {matrix(v)}', f'"w": {matrix(columns)}']
    return ("{\n  " + ",\n  ".join(fields) + "\n}\n").encode("ascii")


def maple(scheme):
    m, k, n = scheme.m, scheme.k, scheme.n

    def matrix(a, b, values):
        rows = [",".join(map(str, values[i:i+b])) for i in range(0, len(values), b)]
        return f"Matrix({a}, {b}, [[" + "],[".join(rows) + "]])"

    lines = []
    for label, a, b in (("A", m, k), ("B", k, n), ("C", n, m)):
        symbols = [f"{label}_{i+1}_{j+1}" for i in range(a) for j in range(b)]
        lines.append(label + ":=" + matrix(a, b, symbols) + ":")
    terms = []
    for u, v, w in scheme.terms:
        wt = [w[i*n+j] for j in range(n) for i in range(m)]
        factors = matrix(m, k, u), matrix(k, n, v), matrix(n, m, wt)
        terms.append("Triad([" + ", ".join(factors) + "])")
    lines.append("Tensor:=TriadSet([" + ", ".join(terms) + "]):")
    lines.append("map(expand,A.B-add(LinearAlgebra:-Trace(LinearAlgebra:-Transpose(op([1,i,1,1],Tensor)).A)"
                 "*LinearAlgebra:-Trace(LinearAlgebra:-Transpose(op([1,i,1,2],Tensor)).B)"
                 f"*LinearAlgebra:-Transpose(op([1,i,1,3],Tensor)),i=1..{len(terms)}));")
    return ("\n".join(lines)+"\n").encode("ascii")


def export(s, out, *, triangle=False):
    """Write all encodings under out, or compare them with the current release."""
    root = HERE.parent
    stem = f"{s.m}x{s.k}x{s.n}_rank{len(s.terms)}_tensor.mpl"
    files = [(Path("schemes") / s.name, encode),
             (Path("schemes") / s.mmc_name, encode_mmc),
             (Path("catalogue/maple") / stem, maple)]
    for rel, encoder in files:
        data = encoder(s)
        if out:
            # build.py historically writes TXT and JSON directly under --out.
            path = out / (rel.name if triangle else rel)
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
        elif (root / rel).read_bytes() != data:
            raise SystemExit(f"File differs: {rel}")
    return len(files)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, help="directory for generated files")
    parser.add_argument("--from-signs", action="store_true",
                        help="also reconstruct the base family using SymPy")
    args = parser.parse_args()
    for s in schemes(args.from_signs):
        export(s, args.out, triangle=True)
        print("Wrote" if args.out else "Verified byte for byte", s.name, s.mmc_name, "and Maple")


if __name__ == "__main__":
    main()

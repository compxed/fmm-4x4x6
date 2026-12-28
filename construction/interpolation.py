"""Reproduce the 15 interpolation and restriction schemes.

Run with Python 3.10+ and the standard library. The default compares all
45 files with the repository. Use --out DIR to write a separate copy.
The notation follows INTERPOLATION.md. No stored factors are inputs.
"""
import argparse
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import comb, factorial, gcd, lcm, prod
from pathlib import Path

from build import Scheme, encode, encode_mmc

ROOT = Path(__file__).resolve().parents[1]
# (r,s,t): {number of columns removed: number of surviving products}.
# Zero indicates that the full parent is also part of the release.
TARGETS = {
    (1, 2, 3): {0: 90},
    (1, 2, 4): {0: 165},
    (1, 2, 5): {0: 273, 1: 265},
    (1, 2, 6): {0: 420, 1: 411, 2: 401, 3: 390},
    (1, 2, 7): {4: 566, 5: 552},
    (1, 3, 4): {3: 463},
    (2, 2, 2): {0: 151},
    (2, 2, 3): {0: 395},
    (2, 2, 4): {0: 855},
    (2, 3, 3): {0: 1220},
}


def difference(nodes, part):
    return tuple(x for x in nodes if x not in part)


def primitive(row):
    """Make a primitive integer vector with positive first nonzero."""
    den = lcm(*(x.denominator for x in row))
    integers = [int(x*den) for x in row]
    sign = 1 if next(x for x in integers if x) > 0 else -1
    scale = F(sign*den, gcd(*integers))
    return tuple(x*scale for x in row), scale


def parent(r, s, t):
    size = r+s+t
    # Node zero represents infinity. Each remaining pair represents x/1.
    finite = [0, 1, -1, 2, -2, 3, -3, 4, -4]
    if (r, s, t) == (2, 2, 2):
        finite[4] = F(1, 2)
    points = [(F(1), F(0))] + [(F(x), F(1)) for x in finite]
    if size > len(points):
        raise ValueError("extend the node list for this type")
    nodes = tuple(range(size))
    bracket = [[a*d-b*c for c, d in points] for a, b in points]

    @lru_cache(None)
    def res(u, v):
        return prod((bracket[i][j] for i in u for j in v), start=F(1))

    def coordinates(reference, count):
        rows = list(combinations(reference, count))
        dual = [(difference(reference, u), res(u, difference(reference, u))) for u in rows]

        @lru_cache(None)
        def left(part):
            return [res(u, part) for u in rows]

        @lru_cache(None)
        def right(part):
            return [res(part, v)/den for v, den in dual]

        return left, right

    p, pbar = coordinates(nodes[:r+s], r)
    h, hbar = coordinates(nodes[:r+t], t)
    ell, ellbar = coordinates(nodes[:s+t], s)
    m, k, n = comb(r+s, r), comb(r+t, t), comb(s+t, s)

    def form(left, right, first, last, splits):
        result = [F(0)] * (len(left(()))*len(right(())))
        for part, rest, den in splits:
            x = left(tuple(sorted(first+part)))
            y = right(tuple(sorted(last+rest)))
            for i, a in enumerate(x):
                if a:
                    weight = a/den
                    for j, b in enumerate(y):
                        if b:
                            result[i*len(y)+j] += weight*b
        return result

    terms = []
    for j in range(min(r, s, t)+1):
        before = len(terms)
        level = nodes[:size-j]
        for I in combinations(level, r-j):
            remaining = difference(level, I)
            for J in combinations(remaining, s-j):
                rest = difference(remaining, J)
                for K in combinations(rest, t-j):
                    S = difference(rest, K)
                    splits = []
                    for H in combinations(S, j):
                        G = difference(S, H)
                        splits.append((H, G, res(G, H)))
                    u, su = primitive(form(p, hbar, J, K, splits))
                    v, sv = primitive(form(h, ellbar, I, J, splits))
                    # F_Y is indexed by (ell', i'). Store W in (i', ell') order.
                    wt = form(ell, pbar, K, I, splits)
                    den = res(I, J)*res(J, K)*res(K, I)*res(I+J+K, S)
                    weight = (-1)**(j*(size+1))/(den*su*sv)
                    w = tuple(weight*wt[q*m+i] for i in range(m) for q in range(n))
                    terms.append((u, v, w))
        count = factorial(size-j)//prod(factorial(d) for d in (r-j, s-j, t-j, 2*j))
        if len(terms)-before != count:
            raise ValueError("incorrect partition count")
    return Scheme(m, k, n, terms)


def rref(rows, width):
    """Reduce over Q, using only the first width columns as pivots."""
    a = [list(map(F, row)) for row in rows]
    pivots = []
    for j in range(width):
        i = len(pivots)
        q = next((h for h in range(i, len(a)) if a[h][j]), None)
        if q is None:
            continue
        a[i], a[q] = a[q], a[i]
        a[i] = [v/a[i][j] for v in a[i]]
        for h in range(len(a)):
            if h != i and a[h][j]:
                a[h] = [x-a[h][j]*y for x, y in zip(a[h], a[i])]
        pivots.append(j)
    if len(pivots) != len(a):
        raise ValueError("dependent restriction directions")
    return a, pivots


def restrict(scheme, d):
    """Evaluate the parent at (A, B P) and postmultiply by Q, with P Q = I."""
    n = scheme.n
    width = n-d

    def direction(row):
        nonzero = [row[i:i+n] for i in range(0, len(row), n) if any(row[i:i+n])]
        base = nonzero[0]
        j = next(i for i, x in enumerate(base) if x)
        if any(x*base[j] != v[j]*y for v in nonzero for x, y in zip(v, base)):
            raise ValueError("expected a rank-one factor")
        return base

    psi = [direction(v) for _, v, _ in scheme.terms[:d]]
    omega = [direction(w) for _, _, w in scheme.terms[:d]]
    reduced, pivots = rref(omega, n)
    # Choose the usual free-variable basis for ker(omega).
    qt = []
    for j in range(n):
        if j in pivots:
            continue
        vec = [F(i == j) for i in range(n)]
        for row, col in zip(reduced, pivots):
            vec[col] = -row[j]
        qt.append(vec)
    # Complete Q with the directions Psi, then take the first rows of its inverse.
    aug = [list(row) + [F(i == j) for j in range(n)]
           for i, row in enumerate(zip(*(qt+psi)))]
    inverse, _ = rref(aug, n)
    p = [row[n:] for row in inverse[:width]]
    if any(sum(x*y for x, y in zip(u, v)) != (i == j)
           for i, u in enumerate(p) for j, v in enumerate(qt)):
        raise ValueError("P Q differs from the identity")

    def transform(matrix, rows):
        groups = [[(i, x) for i, x in enumerate(row) if x] for row in matrix]
        return tuple(sum((rows[start+i]*x for i, x in group), F(0))
                     for start in range(0, len(rows), n) for group in groups)

    terms = []
    for u, v, w in scheme.terms:
        v2, w2 = transform(p, v), transform(qt, w)
        if any(v2) and any(w2):
            terms.append((u, v2, w2))
    return Scheme(scheme.m, scheme.k, width, terms)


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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, help="write coefficients into this directory")
    args = parser.parse_args()
    count = 0
    for triple, targets in TARGETS.items():
        full = parent(*triple)
        for d, rank in targets.items():
            s = restrict(full, d) if d else full
            if len(s.terms) != rank:
                raise ValueError(f"{triple} with d={d} gave {len(s.terms)} products")
            stem = f"{s.m}x{s.k}x{s.n}_rank{rank}_tensor.mpl"
            for rel, data in [(Path("schemes") / s.name, encode(s)),
                              (Path("schemes") / s.mmc_name, encode_mmc(s)),
                              (Path("catalogue/maple") / stem, maple(s))]:
                if args.out:
                    path = args.out / rel
                    path.parent.mkdir(parents=True, exist_ok=True)
                    path.write_bytes(data)
                elif (ROOT / rel).read_bytes() != data:
                    raise SystemExit(f"File differs: {rel}")
                count += 1
            print(f"{s.m}x{s.k}x{s.n}  {rank} products  TXT JSON Maple", flush=True)
    print("Wrote" if args.out else "Reproduced byte for byte:", count, "files")


if __name__ == "__main__":
    main()

"""Reproduce the 16 structured restrictions and the 548-product sum.

Run with Python 3.10+ and the standard library. The default compares all
51 files with the release. Use --out DIR to write a separate copy.
The index maps, signs and product counts are described in CYCLIC.md.
"""
import argparse
from pathlib import Path

from build import SEEDS, Scheme, export, read
from cyclic import cyclic


# A step is (axis, e, eta). Signed one-based indices encode nonzero entries.
# Coordinates refer to the current space, after all preceding steps.
A = ("a", (2,), (1, -2))
B = ("b", (1, -2), (2,))
B0 = ("b", (1, -2), (1,))


def column(j, k):
    return "c", (j,), (j, k)


def pair(j, k):
    return "c", (j, -k), (j,)


# (N, M, K), steps, product counts after successive steps.
PLANS = (
    ((5, 10, 10), (A, ("b", (2,), (2,)), pair(2, 12), column(6, 16),
                   ("c", (10,), (10,))), (420, 379, 350, 324, 298)),
    ((4, 12, 12), (B, pair(2, 14)), (540, 501)),
    ((4, 16, 16), (B, pair(2, 18)), (980, 925)),
    ((5, 10, 10), (B, pair(2, 12)), (465, 426)),
    ((6, 12, 12), (B, pair(2, 14), A, column(7, 19),
                   ("c", (12,), (12,))), (822, 763, 659, 616, 573)),
    ((7, 7, 7), (A, column(2, 9)), (308, 274)),
    ((6, 12, 12), (B, pair(2, 14)), (822, 763)),
    ((7, 14, 14), (A, B0, pair(1, 15), column(8, 22), column(1, 14)),
     (1260, 1174, 1104, 1040, 976)),
    ((7, 14, 14), (A, column(9, 23), column(2, 15)), (1260, 1191, 1122)),
    ((8, 8, 8), (A, column(2, 10)), (472, 425)),
    ((9, 9, 9), (A, column(2, 11)), (684, 622)),
    ((8, 16, 16), (B, pair(2, 18)), (1992, 1881)),
    ((11, 11, 11), (A, column(2, 13)), (1276, 1178)),
    ((12, 12, 12), (A, column(2, 14)), (1668, 1549)),
    ((13, 13, 13), (A, B0, pair(1, 14), column(1, 14),
                    ("c", (12,), (12,))), (2132, 1966, 1835, 1704, 1700)),
    ((15, 15, 15), (A, column(2, 17)), (3300, 3106)),
)


def negate(row):
    return tuple(-x for x in row)


def oriented(row):
    """Factor off the first nonzero sign from a nonzero ternary row."""
    if next(x for x in row if x) < 0:
        return negate(row), -1
    return row, 1


def merge(terms):
    """Collect terms equal up to signs in two factors, retaining first occurrences."""
    while True:
        before = len(terms)
        for i, j, k in ((0, 1, 2), (0, 2, 1), (1, 2, 0)):
            groups = {}
            for term in terms:
                x, sx = oriented(term[i])
                y, sy = oriented(term[j])
                key = x, y
                if key in groups:
                    first, sign = groups[key]
                    factor = sign * sx * sy
                    first[k] = tuple(a + factor*b for a, b in zip(first[k], term[k]))
                else:
                    groups[key] = term, sx * sy
            terms = [t for t, _ in groups.values() if any(t[k])]
        if len(terms) == before:
            return terms


def maps(size, line, normal):
    """Return P, J^T and the sign d with P J = d I."""
    def decode(indices):
        v = [0] * size
        for h in indices:
            v[abs(h)-1] = 1 if h > 0 else -1
        return v

    e, eta = decode(line), decode(normal)
    j = eta.index(1)
    d = sum(x*y for x, y in zip(e, eta))
    if abs(d) != 1:
        raise ValueError("expected eta(e) = +/-1")
    keep = tuple(i for i in range(size) if i != j)
    nz = [(i, x) for i, x in enumerate(eta) if x]

    def project(v):
        dot = sum(x*v[i] for i, x in nz)
        return tuple(d*v[i] - e[i]*dot for i in keep)

    def pullback(v):
        return tuple(v[i] - eta[i]*v[j] for i in keep)

    return project, pullback, d


def rows(flat, width, transform):
    return tuple(x for i in range(0, len(flat), width)
                 for x in transform(flat[i:i+width]))


def columns(flat, width, transform):
    cols = [transform(flat[j::width]) for j in range(width)]
    return tuple(x for row in zip(*cols) for x in row)


def restrict(s, axis, line, normal):
    dims = [s.m, s.k, s.n]
    index = "abc".index(axis)
    p, jt, sign = maps(dims[index], line, normal)
    dims[index] -= 1
    terms = []
    for u, v, w in s.terms:
        if axis == "a":
            u, w = columns(u, s.k, jt), columns(w, s.n, p)
        elif axis == "b":
            u, v = rows(u, s.k, p), columns(v, s.n, jt)
        else:
            v, w = rows(v, s.n, p), rows(w, s.n, jt)
        if any(u) and any(v) and any(w):
            terms.append([u, v, w])
    terms = merge(terms)
    if sign == -1:
        for t in terms:
            t[2] = negate(t[2])
    if any(x not in (-1, 0, 1) for t in terms for row in t for x in row):
        raise ValueError("unexpected non-ternary coefficient")
    return Scheme(*dims, terms)


def coordinates(s, source, target, additions):
    """Shear and permute the last dimension, using the dual action on W."""
    def change(row, dual):
        v = list(row)
        for j, sign in additions:
            if dual:
                v[j] -= sign * row[source]
            else:
                v[source] += sign * row[j]
        v.insert(target, v.pop(source))
        return v

    def inputs(row):
        return change(row, False)

    def outputs(row):
        return change(row, True)

    # A simultaneous sign change of U and W preserves each term.
    terms = [(negate(u), rows(v, s.n, inputs), negate(rows(w, s.n, outputs)))
             for u, v, w in s.terms]
    return Scheme(s.m, s.k, s.n, terms)


def schemes():
    for params, steps, counts in PLANS:
        s = cyclic(*params)
        for step, expected in zip(steps, counts, strict=True):
            s = restrict(s, *step)
            if len(s.terms) != expected:
                raise ValueError(f"{s.name}: expected {expected} terms")
        if (s.m, s.k, s.n) == (3, 8, 17):
            s = coordinates(s, 0, 8, [(j, 1) for j in (6, 7, 8, 15, 16)])
            yield s.append(read(SEEDS, 3, 8, 14, 250))
        elif (s.m, s.k, s.n) == (5, 12, 25):
            s = coordinates(s, 11, 0, [(12, -1)])
        yield s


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

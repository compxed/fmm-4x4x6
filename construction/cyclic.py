"""Reproduce the 24 cyclic schemes, six column restrictions and three sums.

Run with Python 3.10+ and the standard library. The default compares all
99 files with the release. Use --out DIR to write a separate copy.
The definitions and coordinate convention are in CYCLIC.md.
"""
import argparse
from pathlib import Path

from build import SEEDS, Scheme, export, read

# Each triple lists (N, M, K), before the two constant labels are removed.
PARAMETERS = (
    (4, 6, 12), (4, 8, 8), (4, 12, 12), (4, 16, 16),
    (5, 10, 10), (5, 15, 15), (6, 12, 12), (7, 7, 7),
    (7, 14, 14), (8, 8, 8), (8, 16, 16), (9, 9, 9),
    (10, 10, 10), (11, 11, 11), (12, 12, 12), (14, 14, 14),
    (15, 15, 15),
    # Seven rectangular products with 2K > 32.
    (4, 7, 28), (5, 6, 30), (5, 7, 35), (5, 8, 40),
    (6, 7, 42), (6, 8, 24), (7, 8, 56),
)
RESTRICT = {(4, 12, 12), (4, 16, 16), (6, 12, 12),
            (8, 8, 8), (12, 12, 12), (14, 14, 14)}


def potentials(i, length, limit, sign):
    """Prefix vectors for a cut after i. R has sign +1, L has sign ±1."""
    seq = [[0] * (2 * length), [0] * (2 * length)]
    for j in range(2, 2 * limit + 1):
        p = (j + 1) // 2
        v = (i + p) % length
        row = seq[-1].copy()
        if j % 2:
            row[v] += sign
        else:
            row[length + v] += 1
        seq.append(row)
    return seq


def difference(x, y):
    return [a - b for a, b in zip(x, y)]


def prefix_form(i, size, end, first, second):
    """Pair first and second with consecutive prefix sums, then eliminate
    the final label by setting its vector to minus the sum of the others.
    """
    zero = [0] * len(first)
    weights = [zero] * size
    common = difference(first, second)
    for h in range(1, end):
        weights[(i + h) % size] = common
    weights[(i + end) % size] = first
    return tuple(x - y for row in weights[:-1] for x, y in zip(row, weights[-1]))


def cyclic(N, M, K):
    """Return one exact candidate for shape (N-1, M-1, 2K)."""
    if min(N, M, K) < 2 or K % N or K % M:
        raise ValueError("K must be a positive common multiple of N and M")
    terms = []
    for i in range(K):
        c = potentials(i, K, max(N, M), -1)
        d = potentials(i, K, max(N, M), +1)
        for r in range(1, N + 1):
            for q in range(1, M + 1):
                if (r, q) in ((N, 1), (1, M)):
                    continue
                # Six signed entries, with row and column labels taken cyclically.
                t = [[0] * M for _ in range(N)]
                for a, b, weight in ((1, q, -1), (0, 0, -1), (0, q, 1),
                                     (1, 1, 1), (r, 1, -1), (r, 0, 1)):
                    t[(i + a) % N][(i + b) % M] += weight
                u = tuple(x for row in t[:-1] for x in row[:-1])
                v = prefix_form(i, M, q, difference(c[2*r-1], c[2*q]),
                                difference(c[2*r-1], c[2*q-2]))
                w = prefix_form(i, N, r, difference(d[2*r], d[2*q-1]),
                                difference(d[2*r-2], d[2*q-1]))
                if not (any(u) and any(v) and any(w)):
                    raise ValueError(f"zero factor for cut {i}, r={r}, q={q}")
                terms.append((u, v, w))
    if len(terms) != K * (N*M - 2):
        raise ValueError("unexpected cyclic product count")
    return Scheme(N-1, M-1, 2*K, terms)


def drop_column(s):
    """Delete column zero of B and C. Omit every product killed on either side."""
    def cut(row):
        return tuple(v for j, v in enumerate(row) if j % s.n)

    terms = []
    for u, v, w in s.terms:
        v, w = cut(v), cut(w)
        if any(v) and any(w):
            terms.append((u, v, w))
    if len(terms) != len(s.terms) - 3:
        raise ValueError("expected exactly three vanishing terms")
    return Scheme(s.m, s.k, s.n - 1, terms)


def swap(s):
    """Permute the inner and output dimensions in the coefficient tensor."""
    def transpose(v):
        return tuple(v[i*s.n+j] for j in range(s.n) for i in range(s.k))

    return Scheme(s.m, s.n, s.k, [(w, transpose(v), u) for u, v, w in s.terms])


def inner(left, right):
    """Split the inner dimension using a column split in permuted coordinates."""
    return swap(swap(left).append(swap(right)))


def schemes():
    bases = {}
    for params in PARAMETERS:
        s = cyclic(*params)
        yield s
        if params in RESTRICT:
            yield drop_column(s)
        if (s.m, s.k, s.n) in ((3, 5, 24), (3, 7, 16)):
            bases[s.n] = s

    s336 = read(SEEDS, 3, 3, 6, 40)
    s346 = read(SEEDS, 3, 4, 6, 54)
    s374 = swap(read(SEEDS, 3, 4, 7, 63))
    s379 = read(SEEDS, 3, 7, 9, 141)
    yield bases[16].append(s379)
    yield bases[16].append(inner(s336, s346)).append(s374)
    s3312 = s336.append(s336)
    s3824 = inner(s3312.append(s3312), bases[24])
    yield s3824.append(swap(s374.append(s374)))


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

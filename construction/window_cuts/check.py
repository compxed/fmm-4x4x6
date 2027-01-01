"""Independent exact check of the full trilinear tensor, using Python integers."""
from fractions import Fraction
from functools import lru_cache
import gzip
import json
import math
import sys
from pathlib import Path


def load(path):
    raw = Path(path).read_bytes()
    if raw[:2] == b'\x1f\x8b':
        raw = gzip.decompress(raw)
    return json.loads(raw)


@lru_cache(maxsize=16384)
def num(x):
    if type(x) not in (int, str):
        raise ValueError('only integers and rational strings are allowed')
    return Fraction(x)


def verify(scheme):
    a, b, n = scheme['n']
    r = scheme['m']
    if min(a, b, n, r) <= 0 or any(len(scheme[k]) != r for k in 'uvw'):
        raise ValueError('invalid shape')
    d = math.lcm(*(num(x).denominator for k in 'uvw' for row in scheme[k] for x in row))
    def row(f, t, size):
        v = scheme[f][t]
        if len(v) != size:
            raise ValueError('invalid factor size')
        result = [(i, num(x).numerator * (d // num(x).denominator))
                  for i, x in enumerate(v) if num(x)]
        if not result:
            raise ValueError('zero term')
        return result

    # Store every coefficient of A_ij B_kl C_nm, with W in column order.
    arr = [[0]*(b*n*n*a) for _ in range(a*b)]
    for t in range(r):
        u, v, w = (row(f, t, size) for f, size in zip('uvw', (a*b, b*n, n*a)))
        yz = [(j*n*a+k, y*z) for j, y in v for k, z in w]
        for i, x in u:
            q = arr[i]
            for j, h in yz:
                q[j] += x*h
    for i in range(a):
        for j in range(b):
            for k in range(n):
                arr[i*b+j][(j*n+k)*n*a+k*a+i] -= d**3
    for i, q in enumerate(arr):
        if any(q):
            j = next(j for j, x in enumerate(q) if x)
            raise ArithmeticError((i, j//(n*a), j%(n*a), Fraction(q[j], d**3)))
    return (a, b, n, r, d, (a*b*n)**2)


if __name__ == '__main__':
    if len(sys.argv) < 2:
        raise SystemExit('python3 check.py FILE.json [FILE.json.gz ...]')
    for file in sys.argv[1:]:
        a, b, n, r, d, eq = verify(load(file))
        print(f'{file}: {a}x{b}x{n}, {r} products, D={d}, {eq} exact equations OK')

"""Generate exact rational window schemes in MMC's dense cyclic convention.
Run python3 family.py 4 7 8 odd.json to produce <4,7,15>.
Use --even to keep all 16 columns. No external dependencies.
"""
from fractions import Fraction as Q
from math import comb
from itertools import product
import argparse
import json


def inverse_rows(cols):
    # Return the dual rows of a frame given as columns.
    d = len(cols)
    aug = [list(map(Q, v)) + [Q(i == j) for j in range(d)]
           for i, v in enumerate(zip(*cols))]
    for j in range(d):
        h = next((i for i in range(j, d) if aug[i][j]), None)
        if h is None:
            raise ValueError("singular frame")
        aug[h], aug[j] = aug[j], aug[h]
        aug[j] = [t / aug[j][j] for t in aug[j]]
        for i in range(d):
            if i != j and aug[i][j]:
                aug[i] = [a-aug[i][j]*b for a, b in zip(aug[i], aug[j])]
    return [v[d:] for v in aug]


class Frame:
    def __init__(self, d, k, rows=None):
        self.d, self.k = d, k
        if rows is None:
            rows = [[comb(i, j) for j in range(d)] for i in range(k)]
        assert len(rows) == k and all(len(r) == d for r in rows)
        self.rows = rows
        self.prefixes = {}
        self.duals = []
        self.circuits = []
        for m in range(k):
            dual = inverse_rows([self(t) for t in range(m-d, m)])
            self.duals.append(dual)
            c = [-sum(a*b for a, b in zip(v, self(m))) for v in dual] + [Q(1)]
            assert all(c), 'Every d of d+1 consecutive vectors must be independent'
            self.circuits.append(c)

    def __call__(self, t):
        return self.rows[t % self.k]

    def c(self, m, s):
        return self.circuits[m % self.k][self.d+s-m]

    def dual(self, m, s):
        if not m-self.d <= s < m:
            return [0]*self.d
        return self.duals[m % self.k][self.d+s-m]

    def prefix(self, m, s):
        if (m, s) not in self.prefixes:
            self.prefixes[m,s] = [
                sum(self.c(m, t)*self(t)[i] for t in range(m-self.d, s+1)) / self.c(m, s)
                for i in range(self.d)
            ]
        return self.prefixes[m,s]


def outer(x, y):
    return [a*b for a in x for b in y]


def sub(x, y, coef=1):
    return [a-coef*b for a, b in zip(x, y)]


def label(k, m, n, swap=False):
    # F(m,n). With the labels exchanged this gives G(m,n).
    z = [0]*(2*k)
    z[n % k] = 1
    z[k+n % k] = -1
    for i in range(min(m, n)+1, max(m, n)+1):
        z[k+i % k] += 2 if n > m else -2
    return z[k:]+z[:k] if swap else z


def encode(x):
    return int(x) if x.denominator == 1 else str(x)


def build(a, b, k, odd=True, frames=(None, None)):
    if min(a, b) < 1 or k <= max(a, b):
        raise ValueError("use a,b >= 1 and k > max(a,b)")
    if not __debug__:
        raise RuntimeError("run without -O so the exact relation checks stay enabled")
    x, y = Frame(a, k, frames[0]), Frame(b, k, frames[1])
    width = 2*k-int(odd)
    # Use the lifts -b through 0 for all groups at endpoint n = 0 (proof, Section 4).
    terms, groups = [], {}
    for s in range(-b, k-b):
        for m, n in product(range(s, s+a+1), range(s, s+b+1)):
            if (m-s, n-s) in ((0, b), (a, 0)):
                continue
            U = sub(outer(x.prefix(m, s), y(s)),
                    outer(x(s), sub(y(s), y.prefix(n, s))))
            V = sub(outer(y.dual(n, s), label(k, m, n)),
                    outer(y.dual(n+1, s), label(k, m, n+1)))
            W = sub(outer(label(k, n, m+1, True), x.dual(m+1, s)),
                    outer(label(k, n, m, True), x.dual(m, s)))
            W = [Q(t, 2) for t in W]
            if odd:
                V = [V[r*2*k+j]+(V[r*2*k] if j in (1, k, k+1) else 0)
                     for r in range(b) for j in range(1, 2*k)]
                W = W[a:]
                if n == 0:
                    groups.setdefault(m, []).append((len(terms), x.c(m, s)))
            terms.append([U, V, W])
    removed = set()
    if odd:
        assert set(groups) == set(range(1-b, a))
        for m, g in groups.items():
            # Check every exact UV relation before using it.
            T = {}
            for h, c in g:
                U, V, _ = terms[h]
                for i, u in enumerate(U):
                    if u:
                        for j, v in enumerate(V):
                            if v:
                                T[i, j] = T.get((i, j), 0)+c*u*v
            assert not any(T.values()), m
            pivot, cp = g[-1]
            removed.add(pivot)
            for h, c in g[:-1]:
                terms[h][2] = sub(terms[h][2], terms[pivot][2], c/cp)
    rows = [r for t, r in enumerate(terms) if t not in removed]
    assert len(rows) == k*((a+1)*(b+1)-2)-int(odd)*(a+b-1)
    rows = [r for r in rows if all(map(any, r))]
    out = {'n': [a, b, width], 'm': len(rows)}
    for j, name in enumerate('uvw'):
        out[name] = [[encode(v) for v in t[j]] for t in rows]
    return out


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    for name in ('a', 'b', 'k'):
        p.add_argument(name, type=int)
    p.add_argument('output')
    p.add_argument('--even', action='store_true')
    p.add_argument('--frames', help='Optional JSON pair of arrays of k vectors')
    args = p.parse_args()
    frames = (None, None)
    if args.frames:
        with open(args.frames) as f:
            frames = json.load(f)
    result = build(args.a, args.b, args.k, not args.even, frames)
    with open(args.output, 'w') as f:
        json.dump(result, f, separators=(',', ':'))
    print(result['n'], result['m'], 'products')

"""Unequal cyclic windows with a smaller ordered product at the boundary."""
from fractions import Fraction as Q
from functools import lru_cache
from math import gcd, lcm
from pathlib import Path
import json

import numpy as np

from construction.odd_windows.family import Frame, inverse_rows
from construction.cyclic_windows.scale import balance, denoms, factors
from .cross import kernel
from .check import verify

ROOT = Path(__file__).resolve().parent


def read_block(path, bases=None):
    raw = json.loads(path.read_bytes())
    r, a, width = dims = raw["n"]
    out = {"n": list(dims), "m": raw["m"]}
    for j, name in enumerate("uvw"):
        out[name] = []
        for i in range(raw["m"]):
            s = raw[name + "_sparse"][str(i)]
            line = [0] * (dims[j] * dims[(j+1) % 3])
            for k, x in zip(s["i"], s["c"], strict=True):
                line[k] = x
            out[name].append(line)
    verify(out)
    u, v, w = [np.array([list(map(Q, line)) for line in out[name]], dtype=object)
               .reshape(-1, dims[i], dims[(i+1) % 3]) for i, name in enumerate("uvw")]
    if bases:
        A, B = [np.array(m, dtype=object) for m in bases]
        Ai, Bi = [np.array(inverse_rows(m.T.tolist())) for m in (A, B)]
        assert np.array_equal(A @ Ai, np.eye(a)) and np.array_equal(B @ Bi, np.eye(width))
        u, v, w = u @ Ai, A @ v @ B, Bi @ w
    return u, v, w


def linear_form(weights, tensor):
    out = np.zeros(tensor.shape[2:], dtype=object)
    for i, j in zip(*weights.nonzero()):
        out += weights[i, j] * tensor[i, j]
    return out


def stages(a, b, r, fr):
    """Yield the shared stages, then return the boundary of UNEQUAL.md, section 5."""
    d, k, L = r+1, b+1, b-r
    if not 1 <= r < b-a:
        raise ValueError("use 1 <= r < b-a")
    x = Frame(a, L, fr)
    y0 = np.eye(b, dtype=int)
    y = Frame(b, k, np.vstack([y0, -np.ones(b, int)]).tolist())
    F, H = kernel(k, [], range(d))

    def lifted(t):
        return (t // L)*k + d + t % L

    # Regular stages, with the X indices counted on the shorter cycle.
    for h in range(L):
        s = lifted(h)
        for i in range(a+1):
            t = h+i
            m = lifted(t)
            for j in range(b+1):
                if (i, j) in ((0, b), (a, 0)):
                    continue
                n = s+j
                U = (np.outer(x.prefix(t, h), y(s)) + np.outer(x(h), y.prefix(n, s))
                     - np.outer(x(h), y(s)))
                V = (np.outer(y.dual(n, s), F(m, n))
                     - np.outer(y.dual(n+1, s), F(m, n+1)))
                W = (np.outer(H(n, m+1), x.dual(t+1, h))
                     - np.outer(H(n, m), x.dual(t, h)))
                yield U, V, W

    # The r+1 consecutive unpaired stages. P and Q form dual bases.
    P = np.stack([sum(x.c(i, j)*np.array(x(j)) for j in range(i+1)) for i in range(a)])
    dual = np.array(inverse_rows(P.tolist()))
    assert np.array_equal(P @ dual.T, np.eye(a))
    h = np.vstack([y0, np.zeros(b, int)])
    f = np.eye(L+k, dtype=int)[L:]
    e = np.eye(L+k, dtype=int)[:L]
    v = np.stack([[np.outer(h[0]-h[j], F(d+i, j))
                   - np.outer(h[0]-h[j+1], F(d+i, j+1))
                   for j in range(b)] for i in range(a)])
    z = np.stack([[np.outer(h[s]-h[0], f[j])
                   + (j < s)*np.outer(h[j]-h[j+1], f.sum(0))
                   for j in range(b)] for s in range(1, r+1)])
    omega = np.stack([f[j]-f[b]-e[max(j-r, 0):].sum(0) for j in range(b)])
    w = np.stack([[np.outer(o, q) for o in omega] for q in dual])
    g = np.stack([np.outer(e.sum(0), q) for q in dual])
    u = np.stack([np.outer(p, y0[:d].sum(0)) for p in P])
    Y = np.stack([[np.outer(p, t) for t in y0[1:d]] for p in P])

    # Prefix sums and their inverse transpose on the first r columns.
    v[:, :r] = v[:, :r].cumsum(axis=1)
    z[:, :r] = z[:, :r].cumsum(axis=1)
    w[:, :r-1] -= w[:, 1:r].copy()
    return u, Y, v, z, w, g, omega, e, y0


def products(a, b, r, fr, block):
    """Emit (a by b, b by N, N by a) coefficient matrices, in that order."""
    d, L = r+1, b-r
    u, Y, v, z, w, g, omega, _, y0 = yield from stages(a, b, r, fr)
    for i in range(a):
        for j in range(b):
            if j < r:
                yield u[i]-Y[i, j], v[i, j], w[i, j]
                yield Y[i, j], v[i, j]+z[j, j], w[i, j]+g[i]
            else:
                yield u[i], v[i, j], w[i, j]
    for j in range(r):
        for s in range(r):
            if s != j:
                for i in range(a):
                    yield Y[i, s], z[s, j], w[i, j]

    # The last b-r columns are a complete contraction in i. Here we may
    # substitute the standard basis and its dual before calling the block.
    I = np.eye(a, dtype=int)
    Y = np.stack([[np.outer(p, t) for t in y0[1:d]] for p in I])
    W = np.stack([[np.outer(o, q) for o in omega[r:]] for q in I])
    for A, B, C in zip(*block, strict=True):
        assert A.shape == (r, a) and B.shape == (a, L) and C.shape == (L, r)
        yield linear_form(A.T, Y), linear_form(C.T, z[:, r:]), linear_form(B, W)


def primitive(rows):
    for i, triple in enumerate(rows):
        weight, sides = Q(1), []
        for line in triple:
            h = {j: Q(x) for j, x in enumerate(line.ravel().tolist()) if x}
            m = lcm(*(x.denominator for x in h.values()))
            nums = {j: int(m*x) for j, x in h.items()}
            d = gcd(*nums.values())
            if d == 0:
                raise ValueError("zero factor")
            weight *= Q(d, m)
            sides.append({j: x//d for j, x in nums.items()})
        yield i, weight, *sides


def build(a, b, fr, path, r=2, bases=None):
    block = read_block(ROOT / path, bases)
    rows = list(primitive(products(a, b, r, fr, block)))
    expect = (b-r)*((a+1)*(b+1)-2)+a*(b+r*r)+len(block[0])
    if len(rows) != expect:
        raise ValueError("wrong number of products")
    return balance(rows, [a, b, 2*b+1-r], choose=split_scale)[0]


@lru_cache(maxsize=1024)
def divisors(n):
    values = [1]
    for p, power in factors(n).items():
        values = [v*p**b for v in values for b in range(power+1)]
    return sorted(values)


@lru_cache(None)
def split_scale(q, D, profiles):
    """Redistribute numerator factors too, keeping the denominator bounded by D."""
    answer = denoms(q, D, profiles)
    high = int(D*max(abs(v)*profile[0] for v, profile in zip(answer, profiles)))
    if high <= 2*D:
        return answer
    value = abs(q)*D**3
    assert value.denominator == 1
    m, n, k = (p[0] for p in profiles)
    best = (high, 0, 0)
    for i in divisors(int(value)):
        if i*m >= high:
            break
        rest = int(value)//i
        for j in divisors(rest):
            if j*n >= high:
                break
            t = rest//j
            peak = max(i*m, j*n, t*k)
            if peak >= high or peak > best[0]:
                continue
            entries = [(factor*x, count)
                       for factor, (_, counts) in zip((i, j, t), profiles)
                       for x, count in counts]
            score = (peak, sum(c for v, c in entries if v != D),
                     sum(c for v, c in entries if v % D))
            if score < best:
                best = score
                answer = Q(i if q > 0 else -i, D), Q(j, D), Q(t, D)
    return answer

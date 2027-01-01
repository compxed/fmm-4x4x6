"""Cyclic windows for rectangular products, ordered products over the rationals."""

import csv
import math
import sys
from fractions import Fraction as Q
from pathlib import Path
from functools import lru_cache
import numpy as np
import sympy as sp

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
if not __package__:
    sys.path.insert(0, str(ROOT))
from construction.rectangular_windows.local import maps, coord, make as cycle
from construction.cyclic_windows.scale import balance

with (HERE / "inputs.csv").open() as f:
    INPUTS = {r["name"]: ROOT / r["path"] for r in csv.DictReader(f)}


# Rows of the auxiliary a by h times h by 2 multiplication can be split.
# The files are ordinary row-major 2 by h times h by a schemes.
SEEDS = {
    tuple(map(int, f.stem.split("_")[0].split("x")[1:])): (int(f.stem.split("_")[1]), f)
    for f in INPUTS.values() if f.name.startswith("2x")
}


@lru_cache(None)
def plan(a, h):
    ans = [(2 * a * h, (0,))]
    if h == 2:
        return 7 * (a // 2) + 4 * (a % 2), ()
    if h == 3 and a in (3, 4):
        return 5 * a, (a,)
    if (h, a) in SEEDS:
        ans.append((SEEDS[h, a][0], (a,)))
    for i in range(2, a // 2 + 1):
        m, x = plan(i, h)
        n, y = plan(a - i, h)
        if 0 not in x + y:
            ans.append((m + n, x + y))
    return min(ans)


def correction(a, b):
    return min(
        [(a * b, 0)] + [(plan(a, h)[0] + (b - 2 * h) * a, h) for h in range(2, (b - 1) // 2 + 1)]
    )


def orient(a, b):
    return min((correction(x, y)[0], x, y, correction(x, y)[1]) for x, y in [(a, b), (b, a)])


def small(d, h):
    """Terms of <d,h,2> for the shared correction, in ordinary AB order."""
    if h == 2:
        # Row pairs use Strassen. A final unmatched row uses four products.
        patterns = [
            ([1, 4], [1, 4], [1, 4]),
            ([3, 4], [1], [3, -4]),
            ([1], [2, -4], [2, 4]),
            ([4], [-1, 3], [1, 3]),
            ([1, 2], [4], [-1, 2]),
            ([-1, 3], [1, 2], [4]),
            ([2, -4], [3, 4], [1]),
        ]
        for i in range(0, d - 1, 2):
            for x, y, z in patterns:
                yield decode(x, 2, i), decode(y, 2, 0), decode(z, 2, i)
        if d % 2:
            for j in range(2):
                for k in range(2):
                    yield [(d - 1, j, 1)], [(j, k, 1)], [(d - 1, k, 1)]

        return
    offset = 0
    for size in plan(d, h)[1]:
        if h == 3 and size in (3, 4):
            for line in INPUTS[f"mini11_{size}.zt"].read_text().splitlines():
                x, y, z = ([int(u) for u in v.split()] for v in line.split("|"))
                yield decode(x, 3, offset), decode(y, 2, 0), decode(z, 2, offset)
        else:
            assert size > 0
            text = SEEDS[h, size][1].read_text()
            for row in text.splitlines():
                q = list(map(Q, row.split()))
                X, Y, Z = [
                    np.array(t, dtype=object)
                    for t in (q[: 2 * h], q[2 * h : 2 * h + h * size], q[2 * h + h * size :])
                ]

                def triplet(M, off):
                    return [(i + off, j, t) for (i, j), t in np.ndenumerate(M) if t]

                yield (
                    triplet(Y.reshape(h, size).T, offset),
                    triplet(X.reshape(2, h).T, 0),
                    triplet(Z.reshape(2, size).T, offset),
                )
        offset += size


def decode(v, k, off):
    return [(off + (abs(u) - 1) // k, (abs(u) - 1) % k, 1 if u > 0 else -1) for u in v]


def getP(d):
    E = np.eye(d + 1, d, dtype=int)
    P = -(np.roll(E, -1, 0) - E)[1:].T
    X = np.array(sp.Matrix(P).inv(), dtype=int)
    return X, P


@lru_cache(None)
def loc(a, b):
    """Rotate all 2*max(a,b) labels, including the longer side of an overlap."""
    n = max(a, b) + 1
    X, P = getP(a)
    Y, Q = getP(b)
    A, B, C = cycle(a, b, n)
    r = (a + 1) * (b + 1) - 2
    identity = np.eye(2 * n, dtype=int)
    E = np.roll(identity[:n], -1, 0)
    F = identity[n:]
    G = np.vstack(((F + E)[1:], (F - E)[1:]))
    return X @ A[:r] @ Y.T, Q.T @ B[:r] @ G.T, P.T @ C[:r] @ G.T


def transfer(a, d, n, h):
    """b has one form for each entry of the right argument."""
    m = 2 * n + 1
    b = np.eye(d * m, dtype=np.int64).reshape(d, m, d, m).transpose(1, 0, 2, 3)
    weights = {h: -1, h + 1: 1}
    W = b[2 * n].copy()
    for p, s in weights.items():
        W[:p] -= s * b[p, :p]
        for j in range(1, max(a, d)):
            W[:p] += s * (2 * int(j > p) + int(j == p)) * b[n + j, :p]
    U = np.zeros_like(W)
    V = W.copy()
    for j in range(h):
        pair = d - h + j
        U[j] = U[pair] = W[j] - W[pair]
        V[j] = W[pair]
    return U, V, b, weights


def tail(a, d, n, h, U, V, b):
    m = 2 * n + 1
    for x, y, z in small(a, h):
        X = np.zeros((a, d), dtype=np.int64)
        v = np.zeros((d, m), dtype=np.int64)
        w = np.zeros((a, m), dtype=np.int64)
        scales = [math.lcm(*(Q(t).denominator for _, _, t in entries)) for entries in (x, y, z)]
        for i, j, t in x:
            X[i, j] += int(t * scales[0])
            X[i, d - h + j] += int(t * scales[0])
        for j, k, t in y:
            v += int(t * scales[1]) * (U if k == 0 else V)[j]
        for i, k, t in z:
            w[i, (h, 2 * n)[k]] += int(t * scales[2])
        yield X, v, w.T, math.prod(scales)
    for j in range(h, d - h):
        for i in range(a):
            X = np.zeros((a, d), dtype=np.int64)
            X[i, j] = 1
            w = np.zeros((m, a), dtype=np.int64)
            w[-1, i] = 1
            v = V[j].copy()
            if j == h:
                for p in range(i + 1, max(a, d)):
                    v -= 2 * b[n + p, j]
            yield X, v, w, 1


def int_matrix(M):
    q = math.lcm(*(int(x.q) if hasattr(x, "q") else 1 for x in M.ravel()))
    return np.array(M * q, dtype=np.int64), q


@lru_cache(120)
def frames(rows, odd):
    M = np.array(rows, dtype=object)
    if odd:
        M = coord(M)
    return [(int_matrix(P), int_matrix(S)) for P, S in maps(M)]


def factors(M, N, odd, h):
    """Cyclic stages, followed by the shared correction when needed."""
    n, a = M.shape
    d = N.shape[1]
    if n < max(a, d) + 1 or n != len(N):
        raise ValueError("need at least max(a,b)+1 stages")
    m = 2 * n + odd
    coupled = odd and h > 0
    if coupled:
        assert 1 <= h and 2 * h < d
        U, V, b, weights = transfer(a, d, n, h)
    A, B, C = loc(a, d)
    f, g = [frames(tuple(map(tuple, L.tolist())), bool(coupled)) for L in (M, N)]
    for s, (((P, pd), (S, sd)), ((R, rd), (T, td))) in enumerate(zip(f, g, strict=True)):
        # Bounds for the integer matrix products in a stage.
        size = max(a, d)
        if (
            max(map(abs, map(int, P.flat)))
            * max(map(abs, map(int, R.flat)))
            * size**2
            * int(abs(A).max())
            >= 2**62
            or max(max(map(abs, map(int, L.flat))) for L in (S, T)) * size**3 * 128 >= 2**62
        ):
            raise OverflowError("frame too large")
        G = np.zeros((2 * size, m), dtype=np.int64)
        for k in range(size):
            G[k, (s + k + 1) % n] = 1
        for k in range(size):
            G[k + size, n + (s + k + 1) % n] = 1
        H = G.copy()
        Y = T.T @ B @ G
        if coupled:
            for k in range(d):
                p = (s + k + 1) % n
                if s < p:
                    H[k, -1] = weights.get(p, 0)
            for k in range(size):
                p = (s + k + 1) % n
                if s < p:
                    H[k + size, -1] = sum(
                        t * (2 * int(p < j) + int(p == j)) for j, t in weights.items()
                    )
            k = (h - s) % n
            if 1 <= k <= d:
                J = (T[k - 1, :] @ U.reshape(d, -1)).reshape(d, m)
                Y -= B[:, k - 1, k - 1, None, None] * J
        X = P @ A @ R.T
        Z = S.T @ C @ H
        for x, y, z in zip(X, Y, Z, strict=True):
            yield x, y, z.T, 2 * pd * rd * sd * td
    if coupled:
        yield from tail(a, d, n, h, U, V, b)
    elif odd:
        for i in range(a):
            for j in range(d):
                X = np.zeros((a, d), dtype=np.int64)
                Y = np.zeros((d, m), dtype=np.int64)
                Z = np.zeros((m, a), dtype=np.int64)
                X[i, j] = Y[j, -1] = Z[-1, i] = 1
                yield X, Y, Z, 1


def make(M, odd, h=None, N=None):
    if N is None:
        N = M
    n, a = M.shape
    d = N.shape[1]
    if h is None:
        h = (d - 1) // 2
    rows = []
    for i, (x, y, z, den) in enumerate(factors(M, N, odd, h)):
        weight = Q(1, den)
        obj = []
        # Symmetry of the coefficient tensor, keeping the order of multiplication.
        for t in (x, y, z) if a <= d else (x.T, z.T, y.T):
            v = t.ravel()
            g = int(np.gcd.reduce(v))
            assert g > 0
            weight *= g
            obj.append({int(i): int(v[i]) // g for i in np.flatnonzero(v)})
        rows.append((i, weight, *obj))
    return balance(rows, (min(a, d), max(a, d), 2 * n + odd))

"""Seven-dimensional cyclic windows and the odd-width column correction.

A local stage has 62 products. Arrays in this module represent A, B and AB
in ordinary row order. The caller applies the common factor 1/2.
"""

from fractions import Fraction as Q
from itertools import product
from pathlib import Path

import numpy as np
import sympy as sp


def labels(d, seq=None):
    if seq is None:
        seq = list(range(d + 1))
    v = np.eye(d + 1, d, dtype=np.int64)
    w = v.copy()
    w[-1] = -1
    used = set()
    z = []
    for i in seq:
        z.append(w[i] if i not in used else np.zeros(d, dtype=np.int64))
        used.add(i)
    return v[seq], np.array(z)


def make(a, b, k, A=None, B=None):
    u, x = labels(a, A)
    v, y = labels(b, B)
    N, M = len(u), len(v)
    assert np.array_equal(u.T @ x, np.eye(a)) and np.array_equal(v.T @ y, np.eye(b))
    identity = np.eye(2 * k, dtype=np.int64)
    terms = []
    for i in range(k):
        L = identity[(i + np.arange(1, max(N, M) + 1)) % k]
        R = identity[k + (i + np.arange(1, max(N, M) + 1)) % k]
        c = np.cumsum(R - L, axis=0)
        e = np.cumsum(R + L, axis=0)
        p = (i + np.arange(1, N + 1)) % N
        q = (i + np.arange(1, M + 1)) % M
        xx = x[p]
        yy = y[q]
        X = xx.cumsum(axis=0) - xx
        Y = yy.cumsum(axis=0) - yy
        for r, s in product(range(N), range(M)):
            U = np.outer(u[p[r]] - u[p[0]], v[q[s]] - v[q[0]]) - np.outer(
                u[p[r]] - u[p[-1]], v[q[s]] - v[q[-1]]
            )
            V = np.outer(yy[s], c[r] - R[r] - c[s]) + np.outer(Y[s], L[s] - R[s])
            W = np.outer(xx[r], e[r] - e[s] + R[s]) + np.outer(X[r], R[r] + L[r])
            if U.any() and V.any() and W.any():
                terms.append((U, V, W))
    return [np.stack(d) for d in zip(*terms)]


def raw(d=7):
    """Extract one local stage of the cyclic rectangle and rotate its columns."""
    n = d + 1
    E = np.eye(n, d, dtype=int)
    P = -(np.roll(E, -1, 0) - E)[1:].T
    X = np.array(sp.Matrix(P).inv(), dtype=int)
    a, b, c = make(d, d, n)
    identity = np.eye(2 * n, dtype=int)
    E = np.roll(identity[:n], -1, 0)
    F = identity[n:]
    G = np.vstack((F + E, F - E))
    G = G[[j for j in range(2 * n) if j % n]]
    r = n * n - 2
    return X @ a[:r] @ X.T, P.T @ b[:r] @ G.T, P.T @ c[:r] @ G.T


def maps(M):
    """For each frame point, stack its duals in the seven windows containing it."""
    n, d = M.shape
    L = []
    for s in range(n):
        S = []
        for j in range(1, d + 1):
            t = M[[(s + j - h) % n for h in range(1, d + 1)]]
            S.append(sp.Matrix(t.T).inv()[j - 1, :])
        S = sp.Matrix.vstack(*S)
        assert S * sp.Matrix(M[s].tolist()) == sp.ones(d, 1)
        L.append((np.array(S.inv(), dtype=object), np.array(S, dtype=object)))
    return L


def even(M):
    n, d = M.shape
    A, B, C = raw(d)
    R = []
    for s, (P, S) in enumerate(maps(M)):
        G = np.zeros((2 * d, 2 * n), dtype=int)
        for a in range(d):
            j = (s + a + 1) % n
            G[a, j] = G[d + a, n + j] = 1
        R.append([P @ A @ P.T, S.T @ B @ G, S.T @ C @ G])
    return [np.concatenate(t) for t in zip(*R)]


def primitive(M):
    import math

    v = [Q(int(x.p), int(x.q)) if hasattr(x, "q") else Q(x) for x in M.ravel()]
    m = math.lcm(*(x.denominator for x in v))
    a = [int(t * m) for t in v]
    g = math.gcd(*a)
    return [x // g for x in a], Q(g, m)


def read(name):
    for line in Path(__file__).with_name(name).read_text().splitlines():
        yield [[int(z) for z in part.split()] for part in line.split("|")]


def verify(T, n, k, m):
    r = len(T[0])
    R = {}
    for row in zip(*T, strict=True):
        a, b, c = [[(i, x) for i, x in enumerate(z.tolist()) if x] for z in row]
        assert a and b and c
        for i, x in a:
            for j, y in b:
                for h, z in c:
                    R[i, j, h] = R.get((i, j, h), 0) + x * y * z
    for i in range(n * k):
        for j in range(k * m):
            for h in range(n * m):
                if R.get((i, j, h), 0) != int(i % k == j // m and h == m * (i // k) + j % m):
                    raise ValueError((i, j, h))
    return r


def small():
    for m, shift in [(3, 0), (4, 3)]:
        rows = list(read(f"mini11_{m}.zt"))
        T = [np.zeros((len(rows), size), dtype=object) for size in (3 * m, 6, 2 * m)]
        for i, row in enumerate(rows):
            assert len(row) == 3
            for M, v in zip(T, row):
                for h in v:
                    assert 0 < abs(h) <= M.shape[1] and not M[i, abs(h) - 1]
                    M[i, abs(h) - 1] = 1 if h > 0 else -1
        assert verify(T, m, 3, 2) == 5 * m

        def decode(z, k, r):
            return [(r + (abs(h) - 1) // k, (abs(h) - 1) % k, 1 if h > 0 else -1) for h in z]

        for x, y, z in rows:
            yield decode(x, 3, shift), decode(y, 2, 0), decode(z, 2, shift)


def coord(M):
    """Adapt coordinates to the prefix projections at the cut in the cycle."""
    n, d = M.shape
    Z = []
    for a in range(1, d + 1):
        Y = sp.Matrix(M[[k % n for k in range(a)]].T)
        X = sp.Matrix(M[[k % n for k in range(a - d - 1, 0)]].T)
        V = Y.row_join(-X).nullspace()
        assert len(V) == 1
        Z.append(Y * V[0][:a, :])
    L = sp.Matrix.hstack(*Z)
    return np.array(sp.Matrix(M) * L.inv().T, dtype=object)


def prepare(M):
    """Use nested projections to couple column 3 (zero based) and the extra column."""
    M = coord(M)
    n, d = M.shape
    F = maps(M)
    for p in range(1, 7):
        assert np.array_equal(
            sum(np.outer(M[s], F[s][1][p - s - 1]) for s in range(p)),
            np.diag([int(i < p) for i in range(7)]),
        )
    b = (
        np.eye((7 * (2 * n + 1)), dtype=object)
        .reshape(7, (2 * n + 1), 7, (2 * n + 1))
        .transpose(1, 0, 2, 3)
    )
    D = {3: -1, 4: 1}
    W = b[(2 * n)].copy()
    for p, h in D.items():
        W[:p] -= h * b[p, :p]
        for m in range(1, 7):
            W[:p] += h * (2 * int(m > p) + int(m == p)) * b[n + m, :p]
    U = np.zeros_like(W)
    V = W.copy()
    for j in range(3):
        U[j] = U[j + 4] = W[j] - W[j + 4]
        V[j] = W[j + 4]
    T = []
    A, B, C = raw()
    for s, (P, S) in enumerate(F):
        G = np.zeros((14, (2 * n + 1)), dtype=int)
        for k in range(7):
            p = (s + k + 1) % n
            G[k, p] = G[7 + k, n + p] = 1
        H = G.copy()
        for k in range(7):
            p = (s + k + 1) % n
            if s < p:
                H[k, (2 * n)] = D.get(p, 0)
                H[7 + k, (2 * n)] = sum(h * (2 * int(p < t) + int(p == t)) for t, h in D.items())
        BB = S.T @ B @ G
        k = (3 - s) % n
        if 1 <= k <= 7:
            # Remove the prescribed operator on plus 3 and its effect on the last column.
            J = (S[k - 1, :] @ U.reshape(7, -1)).reshape(7, (2 * n + 1))
            BB -= B[:, k - 1, k - 1, None, None] * J
        T.append((P @ A @ P.T, BB, S.T @ C @ H))
    W4 = [
        V[3] - 2 * sum((b[n + m, 3] for m in range(a + 1, 7)), np.zeros_like(V[3]))
        for a in range(7)
    ]
    return [np.concatenate(t) for t in zip(*T)], U, V, W4


def tail(T, U, V, W4, scheme):
    """Correct the three paired coordinates jointly, then the seven single entries."""
    n = len(T[0]) // 62
    Z = []
    E = np.eye(7, dtype=int)
    for x, y, z in scheme:
        a = np.zeros((7, 7), dtype=object)
        b = np.zeros((7, (2 * n + 1)), dtype=object)
        c = np.zeros((7, (2 * n + 1)), dtype=object)
        for i, j, t in x:
            a[i, j] += t
            a[i, j + 4] += t
        for j, k, t in y:
            b += t * (U if k == 0 else V)[j]
        for i, k, t in z:
            c[i, (3, (2 * n))[k]] += 2 * t
        Z.append((a, b, c))
    for a in range(7):
        c = np.zeros((7, (2 * n + 1)), dtype=int)
        c[a, (2 * n)] = 2
        Z.append((np.outer(E[a], E[3]), W4[a], c))
    return [np.concatenate((r, np.stack(t))) for r, t in zip(T, zip(*Z))]

"""Local stage and cyclic dual frames, adapted from compxed/fmm-4x4x6, 10fcc87."""

from itertools import product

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


def maps(M):
    n, d = M.shape
    inv = [sp.Matrix(M[[(p - j) % n for j in range(1, d + 1)]].T).inv() for p in range(n)]
    for s in range(n):
        S = sp.Matrix.vstack(*(inv[(s + j) % n][j - 1, :] for j in range(1, d + 1)))
        assert S * sp.Matrix(M[s].tolist()) == sp.ones(d, 1)
        yield np.array(S.inv(), dtype=object), np.array(S, dtype=object)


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

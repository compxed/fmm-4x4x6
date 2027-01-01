"""Restrict a contraction and eliminate exact dependencies between pairs of factors."""

import json

import numpy as np


def as_json(dim, arrays):
    d = dict(n=list(dim), m=len(arrays[0]))
    for key, a in zip("uvw", arrays):
        d[key] = a.reshape(len(a), -1).tolist()
    return json.dumps(d, separators=(",", ":")).encode()


def init(data, cut):
    d = json.loads(data)
    a, b, c = d["n"]
    X, Y, Z = [
        np.array(d[k], np.int64).reshape(-1, m, n)
        for k, m, n in zip("uvw", [a, b, c], [b, c, a])
    ]

    if cut not in (0, 2):
        raise ValueError(cut)
    if cut == 2:
        # Paired quotient maps with P Q^T = I after coordinate 2 is removed.
        X[:, :, 0] -= X[:, :, 2]
        X[:, :, 1] -= X[:, :, 2]
        Y[:, 3] += Y[:, 2] + Y[:, 0] + Y[:, 1]
    X = np.delete(X, cut, 2)
    Y = np.delete(Y, cut, 1)
    keep = [t for t in range(len(X)) if X[t].any() and Y[t].any() and Z[t].any()]
    return [a, b - 1, c], [X[keep], Y[keep], Z[keep]]


def remove(A, axis, rels):
    U, V, W = [A[(axis + j) % 3] for j in range(3)]
    W = W.copy()
    pivots = {q[0] for q in rels}
    for piv, rel in rels:
        coef = dict(rel)
        if coef[piv] != 1 or set(coef) & pivots != {piv}:
            raise ValueError("bad pivots")
        u, v = [x[list(coef)].reshape(len(coef), -1).astype(object) for x in [U, V]]
        if ((u.T * list(coef.values())) @ v).any():
            raise ArithmeticError("false relation")
        for j, w in coef.items():
            if j != piv:
                W[j] -= w * W[piv]
    A = list(A)
    A[(axis + 2) % 3] = W
    keep = [i for i in range(len(W)) if i not in pivots and W[i].any()]
    return [q[keep] for q in A]


def project(data, cut, ops):
    n, A = init(data, cut)
    for axis, relations in ops:
        A = remove(A, axis, relations)
    return as_json(n, A)

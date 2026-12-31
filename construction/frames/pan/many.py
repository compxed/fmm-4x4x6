from bridge import bridge
import sympy as sp
from cut import combine, indexed, substitute
from generate import it, dual, raw_fields, normalize


def eliminate(X, Y, forms, debug=False):
    """Solve the selected equations for the free row or column coordinates in Y."""
    H = sp.Matrix([u.v.tolist() for u in forms])
    W = H * Y
    rows = list(W.T.rref()[1])
    if debug:
        print("constraints", W.shape, len(rows), "lost", sorted(set(range(len(forms))) - set(rows)))
    W = W[rows, :]
    H = H[rows, :]
    if W.cols != W.rows:
        if debug:
            print("null", [(i, z) for i, z in enumerate(W.nullspace()[0]) if z])
        cols = list(W.rref()[1])
        W = W[:, cols]
        Y = Y[:, cols]
    return X - Y * (W.inv() * (H * X))


def many(f, idx, anchor=0, debug=False):
    d = f["s"]
    n = 2 * d
    L, R = dual(d)
    T = sp.eye(n)
    for r in idx:
        T[:, r] = sp.Matrix(list(R[:, r]) + list(-R[:, r]))
    for r in idx:
        alpha = list(L[r, :]) * 2
        T[r + d, :] += (-sp.Matrix(alpha).T * T / alpha[r + d]) + sp.eye(n)[r + d, :]
    W = T.inv()
    aa = []
    cc = []
    S, P, Q, p = (f[j] for j in ("S", "P", "Q", "p"))
    for r in idx:
        for i in range(d):
            if i != r:
                aa.append(S[r, i])
                if i not in idx:
                    aa.append(p[r, i])
                cc.append(Q[i, r])
                if i not in idx:
                    cc.append(p[i, r])
        aa.extend((S[anchor, r], p[d, r]))
        cc.extend((P[r, anchor], p[d, r]))
    # Edges internal to idx already disappear. Replace their p constraints
    # by the two triangle equations at the anchor, in both orientations.
    for x, y in it.permutations(idx, 2):
        aa.append(f["h"][anchor, x] + f["h"][x, y] + f["h"][y, anchor])
        cc.append(f["a"][anchor, x] + f["a"][x, y] + f["a"][y, anchor])
    keep = [i for i in range(n) if i % d not in idx]
    a = sp.kronecker_product(T[:, keep], sp.eye(n))
    c = sp.kronecker_product(sp.eye(n), W[keep, :].T)
    y = sp.kronecker_product(T[:, idx], sp.eye(n))
    z = sp.kronecker_product(sp.eye(n), W[[r + d for r in idx], :].T)
    return eliminate(a, y, aa, debug), None, eliminate(c, z, cc, debug)


def apply(N, k=2, debug=False):
    f = raw_fields(N // 2)
    s = normalize(indexed(f))
    idx = list(range(2, 2 + k))
    t = substitute(s, many(f, idx, debug=debug))
    if debug:
        print(N, len(s), len(t), "pruned", len(s) - len(t), "aim", k * (8 * N + 2))
        for r in idx:
            print(
                "left",
                r,
                [l[0][-1] for l in t if l[0][:2] == ("B", r)],
                [
                    (j, [l[0][-1] for l in t if l[0][:3] == ("E", r, j)])
                    for j in range(N // 2)
                    if r != j
                ][:5],
            )
    t = combine(t, debug)
    for i in idx:
        t = bridge(t, N, i, cut=2 * k)
    return t

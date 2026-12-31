"""Trilinear aggregation, using the trace convention. All formulae are rational."""

import itertools as it
from fractions import Fraction as F


def fields(d, data, calibration=None):
    """data[i,j] gives raw signed blocks extended with weighted closure."""
    s = d
    m = 2 - d
    w = [1] * d + [m]
    I = range(d + 1)
    if calibration is None:
        g = (data[0, 1][1] + data[1, 0][2] + data[0, 0][0] + data[1, 1][3]) / 3
    else:
        g = calibration
    rho = [data[i, i][0] - g for i in range(d)]
    tau = [data[i, i][2] + g for i in range(d)]
    lam = [-data[i, i][2] - data[i, i][3] for i in range(d)]
    for v in (rho, tau, lam):
        v.append(sum(v) / (-m))
    delta = data[s, s][1] + rho[s] - lam[s] + g
    a, b, c, h = {}, {}, {}, {}
    for i, j in it.product(I, repeat=2):
        x, y, z, l = data[i, j]
        V = delta if i == s else 0
        a[i, j] = x - rho[i] + V
        b[i, j] = y + rho[i] - lam[j] - V
        c[i, j] = z - tau[i] - V
        h[i, j] = l + tau[i] + lam[j] + V

    def rc(v):
        return (
            [sum(w[j] * v[i, j] for j in I) for i in I],
            [sum(w[j] * v[j, i] for j in I) for i in I],
        )

    ra, ca = rc(a)
    rh, ch = rc(h)
    P, Q, S, D, p, U, V = {}, {}, {}, {}, {}, {}, {}
    for i, j in it.product(I, repeat=2):
        P[i, j] = a[i, j] + c[i, j]
        Q[i, j] = b[i, j] + h[i, j]
        S[i, j] = c[i, j] + h[i, j]
        D[i, j] = a[i, j] + b[i, j]
        p[i, j] = b[i, j] + c[j, i] - g
        U[i, j] = 2 * b[i, j] - ra[j] - ca[i]
        V[i, j] = 2 * b[i, j] - rh[j] - ch[i]
    u = [b[i, i] + g for i in I]
    return {
        name: value
        for name, value in locals().items()
        if name in "d m s w g I a b c h P Q S D p U V u ra ca rh ch".split()
    }


def decomposition(f, mode="full"):
    d, m, s, w, g, I = (f[x] for x in ("d", "m", "s", "w", "g", "I"))
    a, b, c, h = (f[x] for x in "abch")
    P, Q, S, D, p, U, V, u = (f[x] for x in "PQSDpUVu")
    terms = []

    def add(t, x, y, z):
        terms.append((label, t, x, y, z))

    def cyc(t, x, y, z):
        add(t, x, y, z)
        add(t, y, z, x)
        add(t, z, x, y)

    def cube(t, x):
        add(t, x, x, x)

    def aggregate(i, j, k, t):
        e = (i, j)
        l = (j, k)
        v = (k, i)
        cube(t, a[e] + a[l] + a[v])
        cube(-t, h[e] + h[l] + h[v])
        cyc(-t, a[e] - c[l] - b[v], a[v] - c[e] - b[l], a[l] - c[v] - b[e])
        cyc(t, h[e] - b[l] - c[v], h[v] - b[e] - c[l], h[l] - b[v] - c[e])

    def corr(e, t):
        cube(2 * t, D[e])
        cube(-2 * t, Q[e])
        cyc(-t, D[e], P[e], U[e])
        cyc(t, S[e], Q[e], V[e])

    for i, j, k in it.permutations(I, 3):
        if i < j and i < k:
            label = ("T", i, j, k)
            aggregate(i, j, k, w[i] * w[j] * w[k])
    for i, j in it.permutations(range(d), 2):
        label = ("E", i, j)
        e = (i, j)
        l = (j, i)
        if mode == "pan":
            aggregate(i, i, j, 1)
            corr(e, -1)
            continue
        cyc(1, D[e], P[e], U[e] + 2 * (P[l] - p[e]))
        cyc(-1, S[e], Q[e], V[e] + 2 * (S[l] - p[e]))
        cyc(1, S[e], p[e], Q[l] + u[i])
        cyc(-1, p[e], P[e], D[l] + u[j])
    A = a[s, s] - g
    H = h[s, s] - g
    C = c[s, s] + g
    k = m - 1
    eta = F(m, m - 2)
    gamma = F(m, k)
    for i in range(d):
        label = ("B", i)
        e = (i, s)
        l = (s, i)
        if mode in ("pan", "edge"):
            aggregate(i, i, s, m)
            aggregate(s, s, i, m * m)
            corr(e, -m)
            corr(l, -m)
            continue
        K = c[e] + c[l] - g
        T = P[e] + P[l] - K
        W = S[e] + S[l] - K
        B = P[l]
        L = S[l]
        r = p[e]
        q = p[l]
        cube(k * m, T + gamma * A)
        cube(-k * m, W + gamma * H)
        cyc(m, S[e] - K, L - r - eta * C, -2 * S[e] + (2 - m) * q + m * H)
        cyc(m, P[e] - q - eta * C, B - K, 2 * B + (m - 2) * r - m * A)
        cyc(m, r, -L + 2 * r + 2 * q - K + u[i] + 2 * eta * C, S[e] - q)
        cyc(m, -P[e] + 2 * r + 2 * q - K + u[i] + 2 * eta * C, q, r - B)
        cyc(m, D[e], P[e], U[e] + 2 * (B - r))
        cyc(m, D[l], B, U[l] + 2 * eta * C)
        cyc(-m, S[e], Q[e], V[e] + 2 * eta * C)
        cyc(-m, L, Q[l], V[l] + 2 * (S[e] - q))
    label = ("C",)
    if mode in ("pan", "edge"):
        for i in I:
            aggregate(i, i, i, F(w[i] ** 3, 3))
            corr((i, i), -(w[i] ** 2))
        return terms
    # Remove the alternating part and compress the symmetric ternary cubic.
    r = eta / gamma
    Z = r * C
    aac = m + 2 * eta
    v = -aac / (r * r)
    l = aac / r - v
    q = 4 * eta / r
    lam = 8 * m - 2 + 6 * gamma + d * (1 - gamma**2) - 3 * l
    L = 3 * m / r
    c0 = (6 * m - 2 - gamma / m * (d - 2 * m) - q) / (2 * L)
    top = 3 * lam / (4 * c0 * c0 - 3 * (2 * c0 - 1))
    add_a = top * (2 * c0 - 1) / 3
    add_z = top / 3
    for j, (side, x) in enumerate([(A, f["ra"][s] + f["ca"][s]), (H, f["rh"][s] + f["ch"][s])]):
        y = -gamma * x + (l - add_a) * side + (v - add_z) * Z + q * g
        if not j:
            cyc(m * m, side, side + Z, y)
        else:
            cyc(-m * m, side + Z, side, y)
    p0 = A - H
    v0 = Z + c0 * (A + H)
    w0 = 6 * L * g + top * v0
    z0 = (lam + 3 * add_a) / 4
    # p0(v0 w0 + z0 p0^2). Choose a^2-b^2=12*z0.
    aa = (12 * z0 + 1) / 2
    bb = (12 * z0 - 1) / 2
    for k0, sign in [(aa, 1), (bb, -1)]:
        for h0 in (1, -1):
            cube(sign * m * m / (24 * k0), k0 * p0 + h0 * (v0 + sign * w0))
    return terms

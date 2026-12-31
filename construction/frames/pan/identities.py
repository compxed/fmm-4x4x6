"""Local checks in the field of rational functions Q(m), independent of dimension."""

from itertools import product
from sympy.polys.fields import field
from sympy.polys.domains import QQ

K, m = field("m", QQ)
d = 2 - m
gamma = m / (m - 1)
eta = m / (m - 2)


class Sparse(dict):
    def __add__(self, other):
        z = Sparse(self)
        for i, v in other.items():
            z[i] = z.get(i, K.zero) + v
            if not z[i]:
                del z[i]
        return z

    def __neg__(self):
        return self * (-1)

    def __sub__(self, other):
        return self + -other

    def __mul__(self, x):
        return Sparse({i: v * x for i, v in self.items() if x and v})

    __rmul__ = __mul__


def var(names):
    return [Sparse({x: K.one}) for x in names.split()]


def t(x, y, z):
    return Sparse(
        {
            (i, j, k): a * b * c
            for (i, a), (j, b), (k, c) in product(x.items(), y.items(), z.items())
        }
    )


def cube(x):
    return t(x, x, x)


def cyc(x, y, z):
    return t(x, y, z) + t(y, z, x) + t(z, x, y)


def rev(T):
    return Sparse({(j, i, k): v for (i, j, k), v in T.items()})


def G(i, j, k):
    def mix(a, b, c):
        return (a[0] - b[2] - c[1], a[3] - b[1] - c[2])

    x = mix(i, j, k)
    y = mix(k, i, j)
    z = mix(j, k, i)
    return (
        cube(i[0] + j[0] + k[0])
        - cube(i[3] + j[3] + k[3])
        - cyc(x[0], y[0], z[0])
        + cyc(x[1], y[1], z[1])
    )


def Z(a, b, c, h, u, v):
    return 2 * (cube(a + b) - cube(b + h)) - cyc(a + b, a + c, u) + cyc(c + h, b + h, v)


def check(label, left, right):
    diff = left - right
    if diff:
        raise ArithmeticError(label, list(diff.items())[:2])
    print(label, "OK")


a, b, c, h, i, j, l, k = var("a b c h i j l k")
U, V, J, L, g, u, v = var("U V J L g u v")
A, H, C, X, Y = var("A H C X Y")
diag = (g, u - g, -g, g)
diag2 = (g, v - g, -g, g)
special = (A + g, -g, C - g, H + g)
e = (a, b, c, h)
f = (i, j, l, k)
P = a + c
D = a + b
S = c + h
Q = b + h
p = b + l - g
B = i + l
E = i + j
F = l + k
R = j + k
q = j + c - g
K0 = c + l - g
T = P + B - K0
W = S + F - K0
pair = Z(*e, U, V) + Z(*f, J, L)
check("diagonal", G(diag, diag, diag), 3 * Z(*diag, U, V))


def directed(D, P, S, Q, p, B, F, R, E, u, v, U, V):
    return (
        cyc(D, P, U + 2 * (B - p))
        - cyc(S, Q, V + 2 * (F - p))
        + cyc(S, p, R + u)
        - cyc(p, P, E + v)
    )


check(
    "ordinary edge",
    G(diag, e, f) + G(diag2, f, e) - pair,
    directed(D, P, S, Q, p, B, F, R, E, u, v, U, V)
    + directed(E, B, F, R, q, P, S, Q, D, v, u, J, L),
)
boundary = (m - 1) * (cube(T + gamma * A) - cube(W + gamma * H))
boundary += cyc(S - K0, F - p - eta * C, -2 * S + (2 - m) * q + m * H) + cyc(
    P - q - eta * C, B - K0, 2 * B + (m - 2) * p - m * A
)
boundary += cyc(p, -F + 2 * p + 2 * q - K0 + u + 2 * eta * C, S - q) + cyc(
    -P + 2 * p + 2 * q - K0 + u + 2 * eta * C, q, p - B
)
boundary += (
    cyc(D, P, U + 2 * (B - p))
    + cyc(E, B, J + 2 * eta * C)
    - cyc(S, Q, V + 2 * eta * C)
    - cyc(F, R, L + 2 * (S - q))
)


def tail(x, y, z, n):
    return -gamma * cyc(x, x, y) + n * (m - (m - 1) * gamma**3) * cube(x) - 2 * eta * cyc(x, C, z)


check(
    "boundary edge",
    G(diag, e, f) + m * G(special, f, e) - pair,
    boundary + tail(A, T, B - K0, 1) - rev(tail(H, W, S - K0, 1)),
)


def summed(a, x):
    return tail(a, x - 2 * m * (a + g) + d * g, x - m * (a - C + 2 * g) + d * g, d)


corner = (
    (m**3 / 3) * G(special, special, special)
    - m**2 * Z(*special, -2 * g - X, -2 * g - Y)
    + m * (summed(A, X) - rev(summed(H, Y)))
)
r = eta / gamma
z = r * C
v1 = -(m + 2 * eta) / (r * r)
l1 = (m + 2 * eta) / r - v1
q1 = 4 * eta / r
lam = 8 * m - 2 + 6 * gamma + d * (1 - gamma**2) - 3 * l1
scale = 3 * m / r
c0 = (6 * m - 2 - gamma / m * (d - 2 * m) - q1) / (2 * scale)
top = 3 * lam / (4 * c0 * c0 - 3 * (2 * c0 - 1))
da = top * (2 * c0 - 1) / 3
dz = top / 3


def orbit(x, y):
    return cyc(x, x + z, -gamma * y + (l1 - da) * x + (v1 - dz) * z + q1 * g)


rem = orbit(A, X) - rev(orbit(H, Y))
p0 = A - H
v0 = z + c0 * (A + H)
w0 = 6 * scale * g + top * v0
z0 = (lam + 3 * da) / 4
for a0, sign in [((12 * z0 + 1) / 2, 1), ((12 * z0 - 1) / 2, -1)]:
    for sgn in (1, -1):
        rem += (sign / (24 * a0)) * cube(a0 * p0 + sgn * (v0 + sign * w0))
check("corner", corner, m * m * rem)

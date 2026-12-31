"""Independent generator. Write coefficients in the tr(ABC) convention."""

from pathlib import Path
from math import gcd, lcm
from pan import decomposition, fields, F, it
import numpy as np

ROOT = Path(__file__).resolve().parent


class Form:
    """Rational form, common positive denominator, Python integer arithmetic."""

    def __init__(self, v, den=1):
        self.v = v
        self.den = den

    def __neg__(self):
        return Form(-self.v, self.den)

    def __add__(self, q):
        if type(q) != Form:
            if q == 0:
                return self
            raise TypeError
        if self.den == q.den:
            return Form(self.v + q.v, self.den)
        d = lcm(self.den, q.den)
        return Form(self.v * (d // self.den) + q.v * (d // q.den), d)

    __radd__ = __add__

    def __sub__(self, q):
        return self + (-q)

    def __mul__(self, q):
        if q == 1:
            return self
        return Form(self.v * int(q.numerator), self.den * int(q.denominator))

    __rmul__ = __mul__

    def __truediv__(self, q):
        return self * F(1, q)

    def primitive(self):
        nz = self.v.nonzero()[0]
        if not len(nz):
            return 0, {}
        g = gcd(*self.v[nz])
        if self.v[nz[0]] < 0:
            g = -g
        return F(g, self.den), {int(i): int(self.v[i] // g) for i in nz}


def dual(d, j=None):
    """Scaled dual frames with the dense row and column both at j."""
    if j is None:
        j = d - 1
    L = np.eye(d, dtype=object)
    L[:, j] = 1
    J = np.eye(d, dtype=object)
    J[:, j] = -1
    J[j, j] = 1
    l = np.vstack([L * (d - 2), L.sum(0)])
    r = J @ np.column_stack([np.eye(d, dtype=object) * 2 - 1, -np.ones(d, dtype=object)])
    assert np.array_equal(r @ np.diag([1] * d + [2 - d]) @ l, 2 * (d - 2) * np.eye(d))
    return l, r


def raw_fields(d, gauge=None, j=None):
    l, r = dual(d, j)

    def make(i, k):
        v = np.outer(l[i, :], r[:, k])

        return [
            Form(
                np.block(
                    [[v * ((a, b) == (x, y)) * (-1) ** y for b in range(2)] for a in range(2)]
                ).ravel(),
                2 * (d - 2),
            )
            for x, y in it.product(range(2), repeat=2)
        ]

    data = {(i, k): make(i, k) for i, k in it.product(range(d + 1), repeat=2)}
    return fields(d, data, gauge)


def normalize(terms):
    out = []
    for tag, t, *tr in terms:
        a = []
        for x in tr:
            f, b = x.primitive()
            if not f:
                break
            t *= f
            a.append(b)
        if len(a) == 3:
            out.append((tag, t, *a))
    return out


def obj(n, rows):
    out = {"n": list(n), "m": len(rows)}
    for j in range(3):
        length = n[j] * n[(j + 1) % 3]
        values = []
        for lbl, t, *tr in rows:
            v = [0] * length
            for i, a in tr[j].items():
                if j == 2:
                    z = a * t
                    a = int(z) if z.denominator == 1 else str(z)
                v[i] = a
            values.append(v)
        out["uvw"[j]] = values
    return out


def square(N):
    assert N % 2 == 0 and N >= 8
    return normalize(decomposition(raw_fields(N // 2)))

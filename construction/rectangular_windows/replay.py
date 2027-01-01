"""Replay the elementary operations saved during the search."""

import json
from fractions import Fraction
import numpy as np


def simplify(raw, denominator, moves):
    """Replay exact elementary changes of basis and two-term cancellations."""
    obj = json.loads(raw)
    dims = obj["n"]
    # Work in units of 1/D. Reject any operation that could overflow.
    values = {0: 0}

    def scaled(x):
        if x not in values:
            y = Fraction(x) * denominator
            assert y.denominator == 1
            values[x] = y.numerator
        return values[x]

    def shear(dst, src, num, den):
        if (
            max(abs(int(src.max())), abs(int(src.min()))) * abs(num) >= 2**61
            or max(abs(int(dst.max())), abs(int(dst.min()))) >= 2**61
        ):
            raise OverflowError("shear")
        step = src * num
        assert den > 0 and not (step % den).any()
        dst += step // den

    factors = []
    for a, key in enumerate("uvw"):
        data = np.array([list(map(scaled, row)) for row in obj[key]], dtype=np.int64)
        factors.append(data.reshape(obj["m"], dims[a], dims[(a + 1) % 3]))
    for line in moves:
        kind, *args = line.split()
        a, i, j, p, q, r, s = map(int, args)
        assert i != j
        x, y, z = (factors[(a + k) % 3] for k in range(3))
        if kind == "B":
            # Row basis change and the inverse transpose on the adjacent factor.
            assert p * s == -r * q
            shear(x[:, i, :], x[:, j, :], p, q)
            shear(z[:, :, j], z[:, :, i], r, s)
        elif kind == "F":
            # The two new cross terms cancel because x[i] and x[j] are proportional.
            assert (p * s * x[i].astype(object) + r * q * x[j].astype(object) == 0).all()
            shear(y[i], y[j], p, q)
            shear(z[j], z[i], r, s)
        else:
            raise ValueError(kind)

    tokens = {0: 0}

    def encode(v):
        if v not in tokens:
            f = Fraction(int(v), denominator)
            tokens[v] = f.numerator if f.denominator == 1 else str(f)
        return tokens[v]

    for key, factor in zip("uvw", factors):
        obj[key] = [list(map(encode, row)) for row in factor.reshape(obj["m"], -1)]
    return json.dumps(obj, separators=(",", ":")).encode()

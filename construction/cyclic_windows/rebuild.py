"""Reconstruct cyclic windows and sums, then check the exact MMC byte streams."""

import argparse
import gzip
import hashlib
import json
from pathlib import Path
from fractions import Fraction

import numpy as np
from scale import balance
from windows import even, small, prepare, tail, primitive

root = Path(__file__).resolve().parent
inputs = {
    (17, 8): "balanced/7x8x17_m616_ZT.json.gz",
    (32, 15): "variants/7x15x32_m2016_ZT.json.gz",
}


def simplify(raw, denominator):
    """Replay exact elementary changes of basis and two-term cancellations."""
    obj = json.loads(raw)
    dims = obj["n"]
    width = dims[2]
    # Store integer multiples of 1/D. Python integer arrays avoid overflow.
    values = {0: 0}

    def scaled(x):
        if x not in values:
            y = Fraction(x) * denominator
            assert y.denominator == 1
            values[x] = y.numerator
        return values[x]

    def shear(dst, src, num, den):
        step = src * num
        assert den > 0 and not (step % den).any()
        dst += step // den

    factors = []
    for a, key in enumerate("uvw"):
        data = np.array([list(map(scaled, row)) for row in obj[key]], dtype=object)
        factors.append(data.reshape(obj["m"], dims[a], dims[(a + 1) % 3]))
    for line in (root / "moves.txt").read_text().splitlines():
        n, kind, *args = line.split()
        if int(n) != width:
            continue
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
            assert (p * s * x[i] + r * q * x[j] == 0).all()
            shear(y[i], y[j], p, q)
            shear(z[j], z[i], r, s)
        else:
            raise ValueError(kind)

    tokens = {0: 0}

    def encode(v):
        if v not in tokens:
            f = Fraction(v, denominator)
            tokens[v] = f.numerator if f.denominator == 1 else str(f)
        return tokens[v]

    for key, factor in zip("uvw", factors):
        obj[key] = [list(map(encode, row)) for row in factor.reshape(obj["m"], -1)]
    return json.dumps(obj, separators=(",", ":")).encode()


def window(width, config):
    M = np.array(config["frame"], dtype=object)
    assert M.shape == (width // 2, 7)
    if width % 2:
        factors = tail(*prepare(M), list(small()))
    else:
        factors = even(M)
    rows = []
    for i, (a, b, c) in enumerate(zip(*factors, strict=True)):
        aux = []
        w = Fraction(1, 2)
        for t in (a, b, c.T):
            v, x = primitive(t)
            assert x
            w *= x
            aux.append({j: u for j, u in enumerate(v) if u})
        rows.append((i, w, *aux))
    assert len(rows) == 31 * width + 11 * (width % 2)
    raw, denominator = balance(rows, (7, 7, width))
    return simplify(raw, denominator)


def block(x, y):
    # Join across the summation index; the output is stored transposed.
    a, b, c = x["n"]
    d, e, f = y["n"]
    assert (a, c) == (d, f)
    out = {"n": [a, b + e, c], "m": x["m"] + y["m"], "u": [], "v": [], "w": []}
    for t, h, left, right in [(x, b, 0, e), (y, e, b, 0)]:
        for u, v, w in zip(t["u"], t["v"], t["w"], strict=True):
            out["u"].append(
                sum(([0] * left + u[j * h : (j + 1) * h] + [0] * right for j in range(a)), [])
            )
            out["v"].append([0] * (left * c) + v + [0] * (right * c))
            out["w"].append(w)
    return json.dumps(out, separators=(",", ":")).encode()


extras = {17: [7, 8], 18: [7], 19: [7], 20: [7], 22: [7], 26: [7], 32: [15]}


def export(raw, expected, directory):
    obj = json.loads(raw)
    name = "x".join(map(str, obj["n"])) + f"_m{obj['m']}_Q.json.gz"
    if hashlib.sha256(raw).hexdigest() != expected:
        raise ValueError(f"{name} reconstruction failed")
    if directory is not None:
        directory.mkdir(parents=True, exist_ok=True)
        (directory / name).write_bytes(gzip.compress(raw, mtime=0))
    print(name, "OK", flush=True)


def load_input(n, b):
    path = root.parents[1] / "schemes" / inputs[n, b]
    return json.loads(gzip.decompress(path.read_bytes()))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run Python without -O")
    cfg = json.loads((root / "frames.json").read_text())
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("widths", nargs="*", type=int, help="widths from 17 to 32, default all")
    parser.add_argument("--out", type=Path, help="also write the reconstructed MMC JSON files here")
    args = parser.parse_args()
    for n in args.widths or range(17, 33):
        if str(n) not in cfg:
            parser.error(f"unknown width {n}")
        opt = cfg[str(n)]
        raw = window(n, opt)
        export(raw, opt["sha256"], args.out)
        for b in extras.get(n, []):
            x = json.loads(raw)
            y = x if b == 7 else load_input(n, b)
            export(block(x, y), opt["extras"][str(b)], args.out)

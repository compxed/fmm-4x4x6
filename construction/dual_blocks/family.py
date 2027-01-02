"""Build a rational scheme for any admissible odd width in families.csv."""
import argparse
import csv
from fractions import Fraction as Q
import gzip
from itertools import product
import json
from math import prod
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
from construction.odd_windows.family import Frame, encode, label, outer, sub


def families():
    with (HERE / "families.csv").open() as f:
        return {(int(row["a"]), int(row["b"])): row for row in csv.DictReader(f)}


def frame(d, k):
    """Polynomial coordinates adapted to the two flags at the cut."""
    return Frame(d, k, [
        [prod(t-i for i in range(j)) * prod(t-i for i in range(k-d+1+j, k))
         for j in range(d)] for t in range(k)
    ])


def seed(path):
    """Read an existing <2,p,q> witness in cyclic order."""
    p, q = map(int, path.name.split("_")[0].split("x")[1:])
    if path.suffix == ".gz":
        data = json.loads(gzip.decompress(path.read_bytes()))
        if data["n"] != [2, p, q] or len(data["u"]) != data["m"]:
            raise ValueError(f"{path} dimensions")
        rows = [tuple(list(map(Q, x)) for x in t)
                for t in zip(data["u"], data["v"], data["w"], strict=True)]
    else:
        rows = []
        for line in path.read_text().splitlines():
            values = list(map(Q, line.split()))
            w = values[2*p+p*q:]
            rows.append((values[:2*p], values[2*p:2*p+p*q], [x for t in zip(w[:q], w[q:], strict=True) for x in t]))
    if any((len(u), len(v), len(w)) != (2*p, p*q, q*2) for u, v, w in rows):
        raise ValueError(f"{path} factor sizes")
    return p, q, rows


def small(row):
    """Permute coefficient axes, then concatenate any row blocks in <a,h,2>."""
    a, h = int(row["a"]), int(row["h"])
    offset = 0

    def transpose(values, n):
        return [v for j in range(n) for v in values[j::n]]

    for path in row["witnesses"].split():
        p, q, terms = seed(ROOT / path)
        if h not in (p, q):
            raise ValueError(path)
        size = q if h == p else p
        for u, v, w in terms:
            if q == h:
                x, y, z = v, w, u
            else:
                x, y, z = transpose(v, q), transpose(u, p), transpose(w, 2)
            yield ([0]*(offset*h) + x + [0]*((a-size-offset)*h), y,
                   [0]*offset + z[:size] + [0]*(a-size) + z[size:] + [0]*(a-size-offset))
        offset += size
    if offset != a:
        raise ValueError("uncovered rows in correction")


def corrections(b, k, h):
    """Right forms for the two outputs in the cut identity, indexed from zero."""
    n = 2*k+1
    w = [[0]*(b*n) for _ in range(b)]
    for j in range(b):
        w[j][j*n+2*k] = 1
        for p, sign in ((h, -1), (h+1, 1)):
            if j < p:
                w[j][j*n+p] -= sign
                for m in range(1, b):
                    w[j][j*n+k+m] += sign * (2*(m > p)+(m == p))
    u = [[0]*(b*n) for _ in range(b)]
    v = w.copy()
    for j in range(h):
        other = b-h+j
        u[j] = u[other] = sub(w[j], w[other])
        v[j] = w[other]
    return u, v


def terms(a, b, k, row):
    """Use the even cyclic stages and route selected outputs across the cut."""
    h, n = int(row["h"]), 2*k+1
    x, y = frame(a, k), frame(b, k)
    u, v = corrections(b, k, h)
    for s in range(k):
        for m, p in product(range(s, s+a+1), range(s, s+b+1)):
            if (m-s, p-s) in ((0, b), (a, 0)):
                continue
            left = sub(outer(x.prefix(m, s), y(s)), outer(x(s), sub(y(s), y.prefix(p, s))))
            right = sub(outer(y.dual(p, s), label(k, m, p)+[0]),
                        outer(y.dual(p+1, s), label(k, m, p+1)+[0]))
            output = sub(outer(label(k, p, m+1, True), x.dual(m+1, s)),
                         outer(label(k, p, m, True), x.dual(m, s)))
            extra = [0]*a
            for j, sign in ((h, -1), (h+1, 1)):
                if s < j:
                    extra = sub(extra, output[j*a:(j+1)*a], -sign)
                    extra = sub(extra, output[(k+j)*a:(k+j+1)*a], -1)
            for j in range(h):
                weight = right[j*n+h] + right[(b-h+j)*n+h]
                if weight:
                    right = sub(right, u[j], weight)
            yield left, right, [Q(t, 2) for t in output+extra]

    for left, right, output in small(row):
        A = [v for i in range(a) for v in
             left[i*h:(i+1)*h]+[0]*(b-2*h)+left[i*h:(i+1)*h]]
        B = [0]*(b*n)
        for j in range(h):
            for r, forms in enumerate((u, v)):
                if right[2*j+r]:
                    B = sub(B, forms[j], -right[2*j+r])
        W = [0]*(a*n)
        W[h*a:(h+1)*a], W[-a:] = output[:a], output[a:]
        yield A, B, W
    for j in range(h, b-h):
        for i in range(a):
            A, B, W = [0]*(a*b), v[j].copy(), [0]*(a*n)
            A[i*b+j] = W[2*k*a+i] = 1
            if j == h:
                for m in range(i+1, b):
                    B[h*n+k+m] -= 2
            yield A, B, W


def build(a, b, n):
    if not __debug__:
        raise RuntimeError("Run without -O to check frame independence")
    row = families().get((a, b))
    if row is None or n % 2 != 1 or n//2 < int(row["k_min"]):
        raise ValueError("choose a listed (a,b) and odd n >= 2*k_min+1")
    expected = (n//2)*int(row["stage"])+int(row["correction"])
    obj = {"n": [a, b, n], "m": expected, "u": [], "v": [], "w": []}
    for term in terms(a, b, n//2, row):
        for key, values in zip("uvw", term, strict=True):
            obj[key].append([encode(t) if t else 0 for t in values])
    if len(obj["u"]) != expected:
        raise ValueError("wrong number of products")
    return obj


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("a", "b", "n"):
        parser.add_argument(key, type=int)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    obj = build(args.a, args.b, args.n)
    with args.output.open("x") as f:
        json.dump(obj, f, separators=(",", ":"))
    print(obj["n"], obj["m"], "products")

"""Replay changes of basis, restrictions, elimination and rescaling over Q."""
import argparse
import csv
import hashlib
import json
import math
import sys
from collections import defaultdict
from fractions import Fraction as F
from functools import reduce
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(REPO))
from construction.grid_variants.rebuild import (
    AX, INC, Q, basis, dot, fmt, kron, lcm, norm, permute, rotated,
    shape, shift, strassen, unjson,
)


def table(name, field):
    with (HERE / name).open(newline="") as stream:
        return {(r["role"], r["format"]): (REPO / r[field], r["sha256"])
                for r in csv.DictReader(stream)}


FILES = table("files.csv", "json")
INPUTS = table("inputs.csv", "path")
TRANSFORMS = json.loads((HERE / "transforms.json").read_bytes())
TIES = json.loads((HERE / "ties.json").read_bytes())
PLANS = json.loads((HERE / "plans.json").read_bytes())
SCALES = json.loads((HERE / "scales.json").read_bytes())


def artifact(role, name):
    path, digest = (INPUTS if role in ("raw", "helper") else FILES)[role, name]
    if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError(f"Digest mismatch for {path}")
    dims, terms = unjson(path)
    assert fmt(dims) == name
    return terms


def get(t):
    if t != norm(t):
        return permute(get(norm(t)), norm(t), t)
    m, k, n = t
    if m == 1:
        return [({(0, i): 1}, {(i, j): 1}, {(0, j): 1}) for i, j in product(range(k), range(n))]
    raise KeyError(t)


def uni(row):
    den = reduce(lcm, {a.denominator for a in row.values()}, 1)
    v = tuple(sorted(((p, x.numerator * (den // x.denominator)) for p, x in row.items())))
    if not v:
        return ()
    g = reduce(math.gcd, (a for p, a in v), 0)
    if v[0][1] < 0:
        g = -g
    return tuple(((p, a // g) for p, a in v))


def matmap(P):
    return [[(a, row[b]) for a, row in enumerate(P) if row[b]] for b in range(len(P[0]))]


def remap(r, j, M):
    out = {}
    for (a, b), x in r.items():
        for i, v in M[b if j else a]:
            p = (a, i) if j else (i, b)
            y = out.get(p, 0) + x * v
            if y:
                out[p] = Q(y)
            else:
                out.pop(p, None)
    return out


def transform(ts, axis, A, B):
    M, N = map(matmap, (A, B))
    (p, i), (q, j) = INC[axis]
    out = []
    for r in ts:
        x = remap(r[p], i, M)
        if not x:
            continue
        y = remap(r[q], j, N)
        if not y:
            continue
        a = list(r)
        a[p] = x
        a[q] = y
        out.append(tuple(a))
    return out


def cutonce(ts, axis, e, f):
    A, B = basis(e, f)
    return transform(ts, axis, A[:-1], B[:-1])


def add(d, v, s):
    for i, x in v.items():
        z = d.get(i, 0) + x * s
        if z:
            d[i] = Q(z)
        else:
            d.pop(i, None)


def relation(rows):
    used = {}
    for ix, r in enumerate(rows):
        v = r.copy()
        p = {ix: 1}
        while v:
            j = min(v)
            x = v[j]
            if j not in used:
                used[j] = (v, p)
                break
            a, b = used[j]
            s = Q(F(-x, a[j]))
            add(v, a, s)
            add(p, b, s)
        if not v:
            return p
    return None


def squeeze(ts, record=None):
    """Eliminate dependent forms in a group with one proportional factor."""
    while True:
        before = len(ts)
        for k in range(3):
            sets = defaultdict(list)
            for i, t in enumerate(ts):
                sets[uni(t[k])].append(i)
            for ids in sets.values():
                if len(ids) < 2:
                    continue
                for a in ((k + 1) % 3, (k + 2) % 3):
                    b = 3 - k - a
                    while len(ids) > 1:
                        h = relation([ts[i][a] for i in ids])
                        if not h:
                            break
                        l = min(h, key=lambda l: (-abs(h[l]), l))
                        out = ts[ids[l]]
                        z = min(out[k])
                        if record is not None:
                            record.append([k, a, len(ids), len(h)])
                        for j, s in h.items():
                            if j == l:
                                continue
                            idx = ids[j]
                            t = list(ts[idx])
                            v = t[b].copy()
                            add(v, out[b], Q(-F(s, h[l]) * F(out[k][z], t[k][z])))
                            t[b] = v
                            ts[idx] = tuple(t) if v else None
                        ts[ids[l]] = None
                        ids = [i for i in ids if ts[i] is not None]
            ts = [r for r in ts if r is not None]
        if len(ts) == before:
            return ts


def change(t, axis, i, j, x):
    for (side, l), a, b, v in zip(INC[axis], (i, j), (j, i), (x, -x)):
        for term in t:
            row = term[side]
            plus = {(a, q) if l == 0 else (p, a): y for (p, q), y in row.items() if (p, q)[l] == b}
            if plus:
                add(row, plus, v)


def flip(t, k, i, j, s):
    a, b = ((k + 1) % 3, (k + 2) % 3)
    k1, k2 = (t[i][k], t[j][k])
    z = min(k1)
    w = F(k1[z], k2[z])
    assert k1 == {p: w * x for p, x in k2.items()}
    add(t[i][a], t[j][a], Q(s))
    add(t[j][b], t[i][b], Q(-s * w))


def perform(ts, ops):
    for op in ops:
        if len(op) == 4:
            change(ts, *op)
        elif op[0] == 'f':
            flip(ts, *op[1:4], F(op[4]))
        else:
            raise ValueError(op)
    return ts


def piece(d):
    return permute(stored(fmt(norm(d))), norm(d), d)


def combine(parts, axis):
    target = list(parts[0])
    target[axis] = 0
    z = []
    for d in parts:
        assert all((i == axis or d[i] == target[i] for i in range(3)))
        z.extend(shift(piece(d), axis, target[axis]))
        target[axis] += d[axis]
    return z


def stored(name):
    if name == '1x3x3':
        return get((1, 3, 3))
    if name == '3x16x23':
        return combine([(3, 8, 23)] * 2, 1)
    if name == '3x14x16':
        return combine([(3, 7, 16)] * 2, 1)
    if name == '3x15x15':
        return combine([(3, 5, 15)] * 3, 1)
    if name == '3x6x23':
        return combine([(3, 6, 21)] + [(3, 6, 2)], 2)
    if name == '2x3x6':
        return combine([(2, 3, 3)] * 2, 2)
    if name == '3x3x13':
        return combine([(3, 3, 6)] * 2 + [(3, 3, 1)], 2)
    if name == '3x3x31':
        return combine([(3, 3, 6)] * 5 + [(3, 3, 1)], 2)
    if name == '3x6x9':
        return combine([(3, 6, 3)] * 3, 2)
    if name == '9x24x27':
        return kron(piece((3, 4, 9)), piece((3, 6, 3)), (3, 6, 3))
    if name == '19x20x22':
        return combine([(19, 20, 20), (19, 20, 2)], 2)
    if name == '7x7x15':
        return artifact('tie', name)
    if ('base', name) in FILES:
        return artifact('base', name)
    return artifact('helper', name)


def align(rows):
    """Move the row span to the last coordinates and return both dual bases."""
    n = len(rows[0])
    pivots = [next((i for i, v in enumerate(r) if v)) for r in rows]
    keep = [i for i in range(n) if i not in pivots]
    I = [[int(i == j) for j in range(n)] for i in range(n)]
    R = [[Q(F(v, r[k])) for v in r] for r, k in zip(rows, pivots)]
    first = []
    for i in keep:
        u = I[i].copy()
        for r, k in zip(R, pivots):
            u[k] = -r[i]
        first.append(u)
    M = first + [I[j] for j in pivots]
    N = [I[j] for j in keep] + R
    assert all((dot(p, q) == int(u == v) for u, p in enumerate(M) for v, q in enumerate(N)))
    return (M, N)


def reconstruct(name, plans, log=None, revised=False):
    if revised and name == '3x4x15':
        return combine([(3, 4, 9), (3, 4, 6)], 2)
    if revised and name == '3x4x16':
        return combine([(3, 4, 9), (3, 4, 7)], 2)
    if name not in plans:
        return stored(name)
    plan = plans[name]['plan']
    if plan[0] == 'b':
        params = plan[1]
        base = params['base']
        target = tuple((2 * a - b for a, b in zip(base, params['remove'])))
        assert norm(target) == shape(name)
        outer, blocks = rotated(strassen(), params)
        t = []
        for position, (row, d) in enumerate(zip(outer, blocks)):
            part = fmt(norm(d))
            inner = permute(reconstruct(part, plans, revised=revised), norm(d), tuple(d))
            if position == 0 and 'corner' in params:
                e, H = params['corner']
                inner = transform(inner, 0, *align([e]))
                P, Q = align(H)
                inner = transform(inner, 2, Q, P)
            before = len(t)
            for r in inner:
                w = tuple(({(i * base[a] + k, j * base[b] + l): x * y for (i, j), x in u.items() for (k, l), y in v.items() if i * base[a] + k < target[a] and j * base[b] + l < target[b]} for (a, b), u, v in zip(AX, row, r)))
                if all(w):
                    t.append(w)
            if log is not None:
                log.append([part, len(inner), len(t) - before])
        t = permute(t, target, norm(target))
    elif plan[0] == 's':
        _, parent, axis, length, other = plan
        a = list(shape(parent))
        dim = a[:]
        dim[axis] += length
        b = a[:]
        b[axis] = length
        assert norm(dim) == shape(name) and norm(b) == shape(other)
        x = reconstruct(parent, plans)
        y = permute(reconstruct(other, plans), shape(other), tuple(b))
        if log is not None:
            log.append([parent, len(x), other, len(y)])
        t = permute(x + shift(y, axis, a[axis]), tuple(dim), shape(name))
    else:
        p = plan[1]
        assert p.get('seed', 'opt') == 'opt'
        d = list(shape(p['name']))
        t = squeeze(artifact('base', p['name']))
        for axis, e, f in p['steps']:
            v = len(t)
            assert d[axis] == len(e) == len(f)
            cut = cutonce(t, axis, e, f)
            w = len(cut)
            t = squeeze(cut)
            if log is not None:
                log.append([axis, v, w, len(t)])
            d[axis] -= 1
        assert d == list(p['dims']) and norm(d) == shape(name)
        t = permute(t, tuple(d), norm(d))
    assert len(t) == plans[name]['cost'], (name, len(t), plans[name]['cost'])
    return t


def scaled(terms, scales):
    for j, (sx, sy) in scales.items():
        a, b = F(sx), F(sy)
        factors = a, b, 1 / (a * b)
        terms[int(j)] = tuple({k: Q(x * v) for k, x in row.items()}
                              for row, v in zip(terms[int(j)], factors))
    return terms


def build(role, name):
    if role == "base":
        cert = TRANSFORMS[name]
        return scaled(perform(artifact("raw", name), cert["ops"]), cert["scales"])
    if role == "tie":
        return reconstruct(name, TIES)
    if role == "projection":
        return reconstruct(name, PLANS)
    if role == "scaled":
        return scaled(artifact("projection", name), SCALES[name])
    if role == "revised" and name == "7x8x31":
        return reconstruct(name, PLANS, revised=True)
    if role == "revised" and name == "19x22x29":
        terms = artifact("projection", name)
        for j in range(6108, 6644):
            u, v, w = terms[j]
            m = reduce(lcm, (x.denominator for x in v.values()), 1)
            terms[j] = (u, {k: Q(x * m) for k, x in v.items()},
                        {k: Q(F(x, m)) for k, x in w.items()})
        return terms
    raise KeyError((role, name))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("formats", nargs="*")
    args = parser.parse_args()
    unknown = set(args.formats) - {name for _, name in FILES}
    if unknown:
        parser.error(f"Unknown formats {sorted(unknown)}")
    count = 0
    for role in ("base", "tie", "projection", "scaled", "revised"):
        for kind, name in FILES:
            if kind != role or (args.formats and name not in args.formats):
                continue
            terms = build(role, name)
            if terms != artifact(role, name):
                raise ValueError(f"Coefficient mismatch for {role} {name}")
            print(role, name, len(terms), "OK", flush=True)
            count += 1
    print(f"Rebuilt {count} coefficient sets exactly.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O.")
    main()

"""Construct the paired boundary and replay the recorded basis changes and flips."""

from fractions import Fraction as Q
from functools import lru_cache
import json
from pathlib import Path

import numpy as np

from construction.cyclic_windows.scale import balance
from construction.odd_windows.family import inverse_rows
from construction.window_cuts.check import load, verify
from construction.window_cuts.unequal import (
    linear_form,
    primitive,
    read_block,
    split_scale,
    stages,
)
from .project import project

ROOT = Path(__file__).resolve().parent
SEEDS = ROOT / "seeds"


def products(a, b, r, fr, block):
    """Pair adjacent labels after the prefix change of the first r columns.

    For r=2 pass one (2,a,b-1) scheme. For larger even r pass two
    schemes of shapes (r,a,t) and (2,a,b-1-t), in cyclic order.
    """
    if r < 2 or r % 2:
        raise ValueError("an even number of at least two labels is required")
    d = r + 1
    u, Y, v, z, w, g, omega, e, y0 = yield from stages(a, b, r, fr)
    for i in range(a):
        for j in range(b):
            if j < r:
                yield u[i] - Y[i, j], v[i, j], w[i, j]
                yield Y[i, j], v[i, j] + z[j, j] - z[j, j ^ 1], w[i, j] + g[i]
            else:
                yield u[i], v[i, j], w[i, j]
    # For each pair {s,s^1} the off-diagonal products share
    # w_s + w_{s^1} + g. Add the other first-r outputs to get
    # the same form for every pair, compensating in those outputs.
    original = np.vstack([omega[0] + e.sum(0), omega[r:]])
    heads = np.array([z[s, s ^ 1] for s in range(r)])
    packed = np.concatenate([heads[:, None], z[:, r:]], axis=1)
    identity = np.eye(a, dtype=int)
    Y = np.stack([[np.outer(p, t) for t in y0[1:d]] for p in identity])

    def subblock(start, M, labels, seed):
        W = np.stack([[np.outer(o, q) for o in labels] for q in identity])
        for A, B, C in zip(*seed, strict=True):
            assert M.shape[:2] == C.T.shape and len(A) == len(M)
            yield (
                linear_form(A.T, Y[:, start : start + len(M)]),
                linear_form(C.T, M),
                linear_form(B, W),
            )

    if r == 2:
        yield from subblock(0, packed, original, block)
        return
    main, side = block
    n = main[1].shape[-1]
    if not 1 <= n <= b - r + 1:
        raise ValueError("invalid width of the shared block")
    yield from subblock(0, packed[:, :n], original[:n], main)
    diff = omega[:r].copy()
    diff[:-1] -= omega[1:r]
    for s in range(0, r, 2):
        other = [j for j in range(r) if j not in (s, s + 1)]
        extra = z[s : s + 2, other] - heads[s : s + 2, None]
        M = np.concatenate([extra, packed[s : s + 2, n:]], axis=1)
        labels = np.concatenate([diff[other], original[n:]])
        yield from subblock(s, M, labels, side)


@lru_cache(None)
def seed(a, k):
    """Load a 2 by a by k scheme, or the 4 by 5 by 12 central block."""
    if (a, k) == (5, 4):
        return [v.transpose(0, 2, 1) for v in reversed(seed(k, a))]
    if (a, k) == (3, 3):
        data = load(SEEDS / "2x3x3.json.gz")
    elif (a, k) == (5, 12):
        data = load(SEEDS / "4x5x12_m168_Q.json.gz")
    elif (a, k) in [(7, 9), (11, 13)]:
        data = load(next(SEEDS.glob(f"2x{a}x{k}_m*.json")))
    elif a >= 6 or (a, k) == (5, 9):
        return read_block(next(SEEDS.glob(f"2x{a}x{k}-r*.json")))
    else:
        f = next(SEEDS.glob(f"2x{a}x{k}_*.txt"))
        t = [j.split() for j in f.read_text().splitlines() if j.strip()]
        data = dict(
            n=[2, a, k],
            m=len(t),
            u=[x[: 2 * a] for x in t],
            v=[x[2 * a : -2 * k] for x in t],
            w=[np.array(x[-2 * k :]).reshape(2, k).T.ravel().tolist() for x in t],
        )
    verify(data)
    r = data["n"][0]
    return [
        np.array([list(map(Q, v)) for v in data[key]], object).reshape(-1, p, q)
        for key, p, q in zip("uvw", (r, a, k), (a, k, r))
    ]


def join(a, ks):
    pieces = [seed(a, k) for k in ks]
    n = sum(ks)
    t = 0
    out = []
    for k, (A, B, C) in zip(ks, pieces):
        out.append(
            (
                A,
                np.pad(B, ((0, 0), (0, 0), (t, n - k - t))),
                np.pad(C, ((0, 0), (t, n - k - t), (0, 0))),
            )
        )
        t += k
    return [np.concatenate(part) for part in zip(*out)]


def widths(a, b):
    if (a, b) == (3, 14):
        return [3, 5, 5]
    if a == 3:
        return [3] * ((b - 1) // 3)
    return {(5, 11): [4, 6], (5, 13): [6, 6], (5, 14): [6, 7]}.get((a, b), [b - 1])


def generate(a, b, fr, order=None, r=2, bases=None):
    if r == 4:
        assert (a, b) == (5, 17)
        sub = (seed(5, 12), seed(5, 4))
        out = list(primitive(products(a, b, r, fr, sub)))
        assert len(out) == 1715
        return balance(out, [a, b, 2 * b + 1 - r], choose=split_scale)[0]
    sub = join(a, widths(a, b))
    if bases:
        M = [np.array(t, dtype=object) for t in bases]
        Mi = [np.array(inverse_rows(t.T.tolist())) for t in M]
        for x, y in zip(M, Mi):
            assert (x @ y == np.eye(len(x))).all()
        sub = [M[i] @ v @ Mi[(i + 1) % 3] for i, v in enumerate(sub)]
    if order:
        A, B, C = sub
        sub = (A, B[:, :, order], C[:, order, :])
    out = list(primitive(products(a, b, 2, fr, sub)))
    assert len(out) == (b - 2) * ((a + 1) * (b + 1) - 2) + a * (b + 2) + len(sub[0])
    return balance(out, [a, b, 2 * b - 1], choose=split_scale)[0]


@lru_cache(None)
def rational(v):
    return Q(v)


def clean(v):
    if isinstance(v, int) or v.denominator == 1:
        return int(v)
    return str(v)


def apply_operations(data, path):
    d = json.loads(data)
    m = d["m"]
    n = d["n"]
    factors = []
    for k, side in enumerate("uvw"):
        arr = np.array(
            [[rational(v) if isinstance(v, str) else v for v in x] for x in d[side]],
            dtype=object,
        )
        factors.append(arr.reshape(m, n[k], n[(k + 1) % 3]))
    for command in path.read_text().splitlines():
        code, *values = command.split()
        axis, i, j, x, xd, y, yd = map(int, values)
        s, t = x if xd == 1 else Q(x, xd), y if yd == 1 else Q(y, yd)
        if i == j:
            raise ValueError(command)
        if code == "B":
            # Simultaneous elementary operations on the two contracted axes.
            if t != -s:
                raise ValueError(command)
            left, right = factors[axis], factors[(axis + 2) % 3]
            left[:, i] += s * left[:, j]
            right[:, :, j] += t * right[:, :, i]
        elif code == "F":
            # The mixed terms must cancel in the common factor.
            u, v, w = [factors[(axis + k) % 3] for k in range(3)]
            if (s * u[i] + t * u[j]).any():
                raise ValueError(command)
            v[i] += s * v[j]
            w[j] += t * w[i]
        else:
            raise ValueError(code)
    for k, matrix in zip("uvw", factors):
        d[k] = [[clean(v) for v in row] for row in matrix.reshape(m, -1)]
    return json.dumps(d, separators=(",", ":")).encode()


@lru_cache(maxsize=40)
def build(fmt, stage="final"):
    p = ROOT / "plans" / (fmt + ".json")
    plan = json.loads(p.read_bytes())
    if "parent" in plan:
        data = build(plan["parent"], plan["stage"])
        data = project(data, plan["cut"], plan["relations"])
    else:
        data = generate(**plan)
    if stage == "base":
        return data
    return apply_operations(data, p.with_suffix(".ops"))

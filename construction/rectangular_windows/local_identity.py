"""Verify the rotated one-stage identities exactly, including padded labels."""

import csv
import math
import sys
from pathlib import Path
import argparse
import numpy as np

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from construction.rectangular_windows.build import loc


def operators(d, D):
    answer = []
    for j in range(D):
        p = np.zeros((d, d), dtype=np.int32)
        if j < d:
            p[:, j] = 1
        u = np.eye(d, dtype=np.int32) - p
        v = u.copy()
        u[j:] = 0
        v[: j + 1] = 0
        answer.append((p, u, v))
    return answer


def prove(a, b):
    D = max(a, b)
    A, B, C = loc(a, b)
    r = len(A)
    assert r == (a + 1) * (b + 1) - 2
    assert r * math.prod(int(np.max(abs(t))) for t in (A, B, C)) < 2**31
    X, Y = operators(a, D), operators(b, D)

    def sparse(t):
        indices = np.nonzero(t)
        return indices, t[indices].astype(np.int32)

    raw = [(sparse(x), y, sparse(z)) for x, y, z in zip(A, B, C, strict=True)]
    checked = 0
    for j in range(2 * D):
        result = np.zeros((a, b, a, b, 2 * D), dtype=np.int32)
        for ((i, q), x), B0, ((o, k), z) in raw:
            h = np.flatnonzero(B0[:, j])
            if not len(h):
                continue
            val = x[:, None, None] * B0[h, j].astype(np.int32)[None, :, None] * z[None, None, :]
            result[
                i[:, None, None],
                q[:, None, None],
                o[None, None, :],
                h[None, :, None],
                k[None, None, :],
            ] += val
        result = result.reshape(a * b, a * b, 2 * D)
        for k in range(2 * D):
            target = 0
            if j == k:
                target = 2 * (
                    np.kron(np.eye(a, dtype=int), Y[k][0])
                    if j < D
                    else np.kron(X[j - D][0], np.eye(b, dtype=int))
                )
            if j >= D and k < D:
                x, u, v = X[j - D]
                y, h, t = Y[k]
                F = np.kron(u, y) - np.kron(x, t)
                G = np.kron(x, h) - np.kron(v, y)
                target = 2 * (2 * F if j - D < k else 2 * G if j - D > k else F + G)
            if np.any(result[:, :, k] != target):
                raise ArithmeticError((a, b, j, k))
            checked += (a * b) ** 2
    return checked


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--all", action="store_true", help="all orientations in windows.csv")
    args = p.parse_args()
    shapes = [(5, 5), (6, 6), (8, 8)]
    if args.all:
        with (Path(__file__).resolve().parent / "windows.csv").open() as f:
            shapes = sorted(set((int(r["a"]), int(r["b"])) for r in csv.DictReader(f)))
    for a, b in shapes:
        print(a, b, prove(a, b), "OK", flush=True)

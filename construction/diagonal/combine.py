"""Build integer sums and seven-block products using the supplied coefficient files."""

from functools import lru_cache
import gzip
import json
from pathlib import Path

import numpy as np
from .project import remove
from .assemble import build

ROOT = Path(__file__).resolve().parent
RECIPES = json.loads((ROOT / "compositions.json").read_bytes())


def fmt(n):
    return "x".join(map(str, n))


def permute(original, target, arrays):
    # Factors correspond to consecutive pairs of dimensions on a cycle.
    axes = list(range(3))
    perm = []
    for dim in target:
        k = next(x for x in axes if original[x] == dim)
        perm.append(k)
        axes.remove(k)
    for i, j in zip(perm, perm[1:] + perm[:1]):
        yield arrays[i] if j == (i + 1) % 3 else arrays[j].transpose(0, 2, 1)


def ordered(n):
    dims = sorted(n)
    if dims[0] == 1:
        m = dims[1] * dims[2]
        f = np.eye(m, dtype=np.int64)
        arrays = [
            f.reshape(m, dims[1], dims[2]).sum(2)[:, None, :],
            f.reshape(m, dims[1], dims[2]),
            f.reshape(m, dims[1], dims[2]).sum(1)[:, :, None],
        ]
    else:
        arrays = get(fmt(dims))
    return list(permute(dims, n, arrays))


def pads(n, left):
    return [(0, x) for x in left], [(x, y - x) for x, y in zip(left, n)]


def compose(n, rule, *, lookup=ordered, dtype=np.int64):
    """Embed supplied coefficient blocks along a split or a seven-product rule."""
    pieces = []
    mode, *values = rule
    if mode in ("a", "b", "c"):
        axis = "abc".index(mode)
        for start, width in ((0, values[0]), (values[0], n[axis] - values[0])):
            offsets = [0] * 3
            sub = list(n)
            offsets[axis] = start
            sub[axis] = width
            triple = []
            for k, block in enumerate(lookup(sub)):
                j = (k + 1) % 3
                arr = np.zeros((len(block), n[k], n[j]), dtype=dtype)
                arr[
                    :,
                    offsets[k] : offsets[k] + sub[k],
                    offsets[j] : offsets[j] + sub[j],
                ] = block
                triple.append(arr)
            pieces.append(triple)
    elif mode == "S":
        mask, *left = values
        positions = pads(n, left)
        for term in RECIPES["outer"][str(mask)]:
            matrices = np.array(term).reshape(3, 2, 2)
            # Zero padding truncates each contracted axis at the shorter support.
            sub = []
            for k in range(3):
                side = max(
                    min(matrices[k].nonzero()[0]), min(matrices[k - 1].nonzero()[1])
                )
                sub.append(positions[side][k][1])
            triple = []
            for k, block in enumerate(lookup(sub)):
                j = (k + 1) % 3
                arr = np.zeros((len(block), n[k], n[j]), dtype=dtype)
                for x, y in zip(*matrices[k].nonzero()):
                    i, h = positions[x][k]
                    u, w = positions[y][j]
                    h, w = min(h, sub[k]), min(w, sub[j])
                    arr[:, i : i + h, u : u + w] += matrices[k, x, y] * block[:, :h, :w]
                triple.append(arr)
            pieces.append(triple)
    else:
        raise ValueError(mode)
    arrays = [np.concatenate(part) for part in zip(*pieces)]
    live = np.logical_and.reduce([part.any((1, 2)) for part in arrays])
    return [part[live] for part in arrays]


@lru_cache(maxsize=30)
def get(name):
    if name in RECIPES["rules"]:
        arr = compose(list(map(int, name.split("x"))), RECIPES["rules"][name])
        for axis, relations in RECIPES.get("eliminate", {}).get(name, []):
            arr = remove(arr, axis, relations)
        return arr

    seed = ROOT / "sub" / (name + ".json.gz")
    # Use reconstructed coefficients for every new window in the composition.
    data = json.loads(
        gzip.decompress(seed.read_bytes()) if seed.exists() else build(name)
    )
    n = data["n"]
    return [
        np.array(data[v], dtype=np.int64).reshape(-1, n[i], n[(i + 1) % 3])
        for i, v in enumerate("uvw")
    ]

"""Rebuild two internal products on a 2 by 3 by 4 grid from local seeds."""
from collections import Counter
import gzip
import json
from pathlib import Path

from construction.coordinates.cuts.rebuild import flip, perform
from construction.grid_variants import rebuild as grid
from construction.six_pairs.rebuild import exact

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
DATA = json.loads((HERE / "local_blocks.json").read_bytes())


def reorder(terms, axes):
    """Specify the actual axis permutation even when two widths are equal."""
    assert sorted(axes) == [0, 1, 2]
    parts = [(grid.AX.index(grid.norm((axes[i], axes[j]))), axes[i] > axes[j])
             for i, j in grid.AX]
    return [tuple({(j, i): x for (i, j), x in t[h].items()} if swap else t[h]
                  for h, swap in parts) for t in terms]


def seed(dims):
    if dims == (4, 4, 6):
        return grid.unjson(ROOT / "schemes/variants/4x4x6_m72_Q.json.gz")[1]
    if dims == (3, 4, 8):
        terms = []
        path = ROOT / "construction/quotients/inputs/3x4x8_72.txt.gz"
        with gzip.open(path, "rt") as source:
            for line in source:
                if line.strip() and not line.startswith("#"):
                    a = [grid.Q(v) for v in line.split()]
                    assert len(a) == 68
                    terms.append((grid.sparse(a[:12], 4), grid.sparse(a[12:44], 8),
                                  grid.sparse(a[44:], 8)))
        assert len(terms) == 72
        return terms
    rank = {(2, 3, 4): 20, (3, 4, 4): 38, (4, 4, 4): 48}[dims]
    folder = ROOT / "construction/coordinates/blocks/seeds"
    return grid.seed(folder / f"{grid.fmt(dims)}_{rank}.txt")[1]


def oriented(dims, basis, axes):
    shape = grid.norm(dims)
    assert tuple(shape[i] for i in axes) == dims
    t = seed(shape)
    if basis == 1:
        perform(t, DATA["bases"][grid.fmt(shape)])
    elif basis == 2:
        assert shape == (4, 4, 4)
        perform(t, DATA["other_444"])
    else:
        assert basis == 0
    return reorder(t, axes)


def build(name):
    """Use one or three flips, dual projections and grouped inner calls."""
    plan = DATA["blocks"][name]
    target = grid.shape(name)
    outer = seed((2, 3, 4))
    flip(outer, 0, 0, 14, 1)
    if target == (8, 11, 14):
        axis, pairs = 2, [(0, 14), (4, 15), (8, 17), (10, 18)]
        remove, hits = [0, 1, 2], [0, 5, 5]
    else:
        assert target == (8, 12, 15)
        flip(outer, 0, 15, 4, 1)
        flip(outer, 0, 10, 18, -2)
        axis, pairs = 1, [(4, 18), (14, 17)]
        remove, hits = [0, 0, 1], [0, 0, 5]
    base = (4, 4, 4)
    ef = [((), ()), ((0, 0, 1), (1, 0, -1)), ((1, 0, 0, 0), (1, -1, -1, 1))]
    terms, sizes = grid.rotated(outer, dict(EF=ef, base=base, remove=remove, h=hits))
    groups = pairs + [(i,) for i in range(len(terms)) if all(i not in p for p in pairs)]
    result = []
    calls = Counter()
    for ids, (reverse, basis, order) in zip(groups, plan["calls"], strict=True):
        if reverse:
            ids = ids[::-1]
        sub, dims = grid.merge([terms[i] for i in ids], axis if len(ids) == 2 else None,
                               [sizes[i] for i in ids], base, target,
                               lookup=lambda d: oriented(d, basis, order))
        calls[grid.norm(dims), len(sub)] += 1
        result.extend(sub)
    expected = ({((4, 4, 6), 72): 4, ((4, 4, 4), 48): 7,
                 ((3, 4, 4), 38): 4, ((2, 3, 4), 20): 1} if axis == 2 else
                {((3, 4, 8), 72): 2, ((4, 4, 4), 48): 15, ((3, 4, 4), 38): 1})
    assert calls == expected and len(result) == plan["products"]
    exact(target, result)
    return target, result

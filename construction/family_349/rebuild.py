"""Reproduce the 74 selections and certify each stored pair relation over Q.

Uses the original inputs and the two earlier block libraries. Target files are
opened only for comparison, after the corresponding construction is complete.
"""
import argparse
import csv
import gzip
import hashlib
import json
import sys
import tempfile
from collections import defaultdict
from functools import lru_cache
from math import lcm, prod
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path[:0] = [str(REPO), str(REPO / 'construction')]
import grid
from construction.coordinates.blocks import rebuild as blocks
from construction.coordinates.cuts import rebuild as cuts
from construction.grid_variants import rebuild as g

RECIPES = json.loads((HERE / 'recipes.json').read_bytes())
PLAN = json.loads((HERE / 'blocks.json').read_bytes())


def load_inputs():
    with (g.HERE / 'inputs.csv').open() as stream:
        for record in csv.DictReader(stream):
            path = REPO / record['path']
            if hashlib.sha256(path.read_bytes()).hexdigest() != record['sha256']:
                raise ValueError(f'Input checksum mismatch for {path.name}')
            g.INPUTS[path.name] = path


@lru_cache(None)
def prime_powers(n):
    """Factor the denominator using the primes in the auxiliary schemes."""
    result = []
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 71, 83,
              311, 1427, 609236223286087):
        a = 0
        while n % p == 0:
            n //= p
            a += 1
        if a:
            result.append((p, a))
        if n == 1:
            break
    if n != 1:
        raise ValueError(f'Unexpected denominator factor {n}')
    return result


@lru_cache(None)
def rescale(scales):
    """Transfer powers of each prime between the three factors of a term."""
    q = prod(scales).denominator
    old = lcm(*(x.denominator for x in scales))
    if prod(p ** ((a + 2) // 3) for p, a in prime_powers(q)) == old:
        return scales
    factors = list(scales)
    for p, _ in prime_powers(old):
        def valuation(x):
            u, v = x.numerator, x.denominator
            a = 0
            while u % p == 0:
                u //= p
                a += 1
            while v % p == 0:
                v //= p
                a -= 1
            return a

        orders = list(map(valuation, factors))
        floor = min(0, sum(orders) // 3)
        for i in range(3):
            while orders[i] < floor:
                j = max(range(3), key=lambda k: (orders[k], factors[k]))
                assert orders[j] > floor
                factors[j] /= p
                factors[i] *= p
                orders[j] -= 1
                orders[i] += 1
    assert prod(factors) == prod(scales)
    return tuple(factors)


def balance(terms):
    result = []
    for t in terms:
        rows, scales = zip(*(g.primitive(row) for row in t))
        factors = rescale(scales)
        if scales != factors:
            t = tuple({p: g.Q(w*x) for p, x in row.items()}
                      for row, w in zip(rows, factors))
        result.append(t)
    return result


@lru_cache(None)
def compose(name):
    if name in PLAN['inputs']:
        entry = PLAN['inputs'][name]
        path = REPO / entry['path']
        if hashlib.sha256(path.read_bytes()).hexdigest() != entry['sha256']:
            raise ValueError(f'Changed source {path}')
        dims, terms = g.seed(path) if path.suffix == '.txt' else g.unjson(path)
        assert dims == g.shape(name)
        return balance(terms) if entry.get('balance') else terms
    op, a, b = PLAN['steps'][name]
    return grid.combine(g.shape(name), op, g.shape(a), g.shape(b),
                        [compose(a), compose(b)])


def eliminate(terms, steps):
    """Prove all sparse relations before redistributing the remaining factor."""
    for step in steps:
        assert len(terms) == step['before']
        a = ['UV', 'VW', 'WU'].index(step['pair'])
        b, c = (a + 1) % 3, (a + 2) % 3
        relations = {int(p): {int(i): g.Q(x) for i, x in row.items()}
                     for p, row in step['relations'].items()}
        out = list(terms)
        for p, row in relations.items():
            assert row[p] == 1 and set(row).intersection(relations) == {p}
            assert all(0 <= i < len(terms) for i in row)
            residual = defaultdict(int)
            for i, h in row.items():
                for x, u in terms[i][a].items():
                    for y, v in terms[i][b].items():
                        residual[x, y] += h * u * v
            if any(residual.values()):
                raise ValueError(f"Invalid {step['pair']} relation at product {p}")
            for i, h in row.items():
                if i == p:
                    continue
                t = list(out[i])
                t[c] = t[c].copy()
                cuts.add(t[c], terms[p][c], -h)
                out[i] = tuple(t)
            out[p] = None
        terms = cuts.squeeze([t for t in out if t and all(t)])
    return terms


def expand(plan):
    """Expand a shortened 80-product grid, optionally aligning an inner axis."""
    bases = {'sparse': compose('3x4x9'), 'practical': g.get((3, 4, 9))}
    terms, sizes = g.rotated(bases[plan['outer']], plan)
    dims = tuple(plan['dims'])
    groups = plan['groups']
    used = {i for _, *ids in groups for i in ids}
    assert len(used) == sum(len(group) - 1 for group in groups)
    units = groups + [[None, i] for i in range(80) if i not in used]
    library = blocks.inner if plan['lookup'] == 'coordinates' else g.get

    @lru_cache(None)
    def lookup(t):
        src = (g.permute(bases[plan['inner']], (3, 4, 9), t)
               if g.norm(t) == (3, 4, 9) else library(t))
        if plan['direction']:
            axis, e = plan['direction']
            if len(e) == t[axis]:
                j = next(i for i, x in enumerate(e) if x)
                f = [int(i == j) for i in range(len(e))]
                pair = g.basis(f, e) if axis == 0 else g.basis(e, f)
                src = cuts.transform(src, axis, *pair)
        return src

    result = []
    for axis, *ids in units:
        block, _ = g.merge([terms[i] for i in ids], axis, [sizes[i] for i in ids],
                           plan['base'], dims, lookup=lookup)
        result.extend(block)
    result = g.permute(result, dims, g.norm(dims))
    if plan['steps']:
        result = eliminate(result, plan['steps'])
    return g.optimize(cuts.squeeze(result))[0]


def construct(name, recipe):
    kind = recipe['kind']
    dims = g.shape(name)
    if kind == 'input':
        return compose(name)
    if kind == 'compose':
        terms = cuts.squeeze(list(compose(name)))
        return balance(terms) if recipe['balance'] else terms
    if kind == 'grid':
        return expand(recipe)
    if kind == 'reduce':
        terms = construct(name, recipe['base'])
        return eliminate(cuts.squeeze(list(terms)), recipe['steps'])
    if kind == 'sum':
        a, b = recipe['parts']
        terms = [construct(a, RECIPES[a]), compose(b)]
        return cuts.squeeze(grid.combine(dims, 'sum', g.shape(a), g.shape(b), terms))
    if kind == 'join':
        axis, parent, extra = recipe['join']
        target = list(dims)
        target[axis] -= extra[axis]
        left = g.permute(construct(parent, RECIPES[parent]), g.shape(parent), tuple(target))
        right = g.shift(g.get(tuple(extra)), axis, target[axis])
        return g.optimize(cuts.squeeze(left + right))[0]
    raise ValueError(kind)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('formats', nargs='*')
    args = parser.parse_args()
    if not __debug__:
        parser.error('Run with assertions enabled.')
    load_inputs()
    with (HERE / 'results.csv').open() as stream:
        rows = {r['format']: r for r in csv.DictReader(stream)}
    assert len(rows) == 74 and rows.keys() == RECIPES.keys()
    with tempfile.TemporaryDirectory() as folder:
        local = Path(folder) / 'result.json.gz'
        for name in args.formats or rows:
            r = rows[name]
            terms = construct(name, RECIPES[name])
            assert len(terms) == int(r['products'])
            assert sum(len(v) for t in terms for v in t) == int(r['nonzero'])
            g.emit(local, g.shape(name), terms)
            data = gzip.decompress(local.read_bytes())
            assert hashlib.sha256(data).hexdigest() == r['json_sha256'], name
            assert data == gzip.decompress((REPO / r['json']).read_bytes()), name
            print(name, len(terms), 'OK', flush=True)


if __name__ == '__main__':
    main()

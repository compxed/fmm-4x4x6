"""Reproduce the 51 catalogue entries and the additional cyclic family blocks."""
import argparse
import csv
import gzip
import hashlib
import json
import sys
from functools import lru_cache
from itertools import permutations
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE.parent))
from cyclic import cyclic
if __package__:
    from .cycles import paired, two_periods
else:
    from cycles import paired, two_periods

PLANS = json.loads((HERE / 'plans.json').read_bytes())
AXES = ((0, 1), (1, 2), (0, 2))


def load(row):
    raw = (ROOT / row['json']).read_bytes()
    if hashlib.sha256(raw).hexdigest() != row['sha256']:
        raise ValueError(f"Checksum mismatch for {row['json']}")
    return json.loads(gzip.decompress(raw) if row['json'].endswith('.gz') else raw)


def blank(dims):
    return dict(n=list(dims), m=0, u=[], v=[], w=[])


def direct(dims, plan):
    out = blank(dims)
    terms = paired(plan, cyclic) if plan['kind'] == 'paired' else two_periods(plan)
    a, b, n = dims
    for u, v, w in terms:
        if plan['a'] > plan['b']:
            u, v, w = {(j, i): x for (i, j), x in u.items()}, w, v
        for key, row, width, stride in (('u', u, a*b, b), ('v', v, b*n, n), ('w', w, a*n, a)):
            dense = [0] * width
            for (i, j), value in row.items():
                dense[j*stride+i if key == 'w' else i*stride+j] = value
            out[key].append(dense)
        out['m'] += 1
    return out


def place(out, source, shape, shift):
    """Permute axes, then embed the block at its coordinate offset."""
    src = source['n']
    perm = next(p for p in permutations(range(3)) if [src[h] for h in p] == shape)
    for k, (a, b) in enumerate(AXES):
        i, j = perm[a], perm[b]
        h = AXES.index(tuple(sorted((i, j))))
        slots = []
        for x in range(shape[a]):
            for y in range(shape[b]):
                r, s = (x, y) if i < j else (y, x)
                pos = s*src[0]+r if h == 2 else r*src[max(i, j)]+s
                r, s = x+shift[a], y+shift[b]
                dest = s*out['n'][0]+r if k == 2 else r*out['n'][b]+s
                slots.append((pos, dest))
        for row in source['uvw'[h]]:
            expanded = [0] * (out['n'][a]*out['n'][b])
            for pos, dest in slots:
                expanded[dest] = row[pos]
            out['uvw'[k]].append(expanded)
    out['m'] += source['m']


def join(dims, axis, left, right, parts):
    expected = left.copy()
    expected[axis] += right[axis]
    if expected != dims or any(left[i] != right[i] for i in range(3) if i != axis):
        raise ValueError('Incompatible block sizes')
    out = blank(dims)
    shift = [0, 0, 0]
    place(out, parts[0], left, shift)
    shift[axis] = left[axis]
    place(out, parts[1], right, shift)
    return out


@lru_cache(None)
def build(name):
    if name in PLANS['inputs']:
        return load(PLANS['inputs'][name])
    dims = list(map(int, name.split('x')))
    if name == '3x12x19':
        # This is the dyadic family block, separate from the catalogue selection.
        first = join([3, 4, 19], 2, [3, 4, 12], [3, 4, 7],
                     [build('3x4x12'), build('3x4x7')])
        return join(dims, 1, [3, 4, 19], [3, 8, 19], [first, build('3x8x19')])
    if name == '3x12x104':
        out = blank(dims)
        for u, v, w in cyclic(4, 13, 52).terms:
            out['u'].append(list(u))
            out['v'].append(list(v))
            out['w'].append([w[i*104+j] for j in range(104) for i in range(3)])
            out['m'] += 1
        return out
    plan = PLANS['schemes'][name]
    if plan['kind'] == 'sum':
        return join(dims, plan['axis'], *plan['shapes'], [build(f) for f in plan['parts']])
    return direct(dims, plan)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('formats', nargs='*')
    args = parser.parse_args()
    with (HERE / 'results.csv').open() as stream:
        rows = {r['format']: r for r in csv.DictReader(stream)}
    with (HERE / 'family/bases.csv').open() as stream:
        for row in csv.DictReader(stream):
            if int(row['width']) in (19, 51, 52, 54, 79, 104):
                rows['3x12x' + row['width']] = row
    for name in args.formats or rows:
        if name not in rows:
            parser.error(f'Unknown output {name}')
        result = build(name)
        if result != load(rows[name]):
            raise ValueError(f'Coefficient mismatch for {name}')
        print(f"{name} {result['m']} OK", flush=True)


if __name__ == '__main__':
    main()

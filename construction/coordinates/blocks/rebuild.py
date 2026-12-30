"""Reproduce 58 block compositions and ten small outer variants."""
import argparse
import csv
import hashlib
import json
import sys
import tempfile
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(REPO))
from construction.grid_variants import rebuild as g

PENCILS = HERE / 'pencils'
SPLITS = {(3,4,11):9, (2,2,4):2, (2,2,5):4, (2,3,7):3, (2,3,8):4,
          (2,3,9):4, (2,4,10):5, (3,3,8):6, (3,6,7):3, (4,4,12):10,
          (4,6,9):6}
PLANS = json.loads((HERE / 'p36.json').read_bytes()) | json.loads((HERE / 'extra.json').read_bytes())
REFINEMENTS = json.loads((HERE / 'refinements.json').read_bytes())


def combine(a, b, x):
    return {p: g.Q(v) for p in a.keys() | b.keys()
            if (v := a.get(p, 0) + x * b.get(p, 0))}


@lru_cache(None)
def outer(filename):
    """Apply one ordered list of changes to the unmodified outer tensor."""
    grouped = filename.startswith('grouped_')
    name = filename.removeprefix('grouped_').split('_')[0]
    path, = (PENCILS / 'start').glob(name + '_*')
    dims, terms = g.seed(path)
    steps = json.loads((PENCILS / (name + '.json')).read_bytes())
    if grouped:
        assert name == '4x5x6'
        steps += [[2,24,48,0,-1], [1,65,24,2,1], [0,24,75,1,1]]
    for h, i, j, k, t in steps:
        x = Fraction(t)
        other = 3 - h - k
        a, b = list(terms[i]), list(terms[j])
        p = min(a[h])
        c = Fraction(b[h][p], a[h][p])
        assert b[h] == {p: c * v for p, v in a[h].items()}
        a[k] = combine(a[k], b[k], x)
        b[other] = combine(b[other], a[other], -x / c)
        terms[i], terms[j] = tuple(a), tuple(b)
    assert (dims, terms) == g.unjson(PENCILS / (filename + '.gz'))
    return terms


@lru_cache(None)
def inner(t):
    if t != g.norm(t):
        return g.permute(inner(g.norm(t)), g.norm(t), t)
    a, b, c = t
    if a == 1:
        return [({(0,i):1}, {(i,j):1}, {(0,j):1}) for i in range(b) for j in range(c)]
    if t == (2,2,2):
        return g.strassen()
    if t in SPLITS:
        p = SPLITS[t]
        return inner((a,b,p)) + g.shift(inner((a,b,c-p)), 2, p)
    if t in ((4,6,6), (4,6,8), (4,8,10)):
        half = tuple(n // 2 for n in t)
        return g.kron(g.strassen(), inner(half), half)
    file, = (HERE / 'seeds').glob(g.fmt(t) + '_*')
    dims, rows = g.seed(file)
    assert dims == t
    return rows


def build(row):
    name = row['format']
    if name in REFINEMENTS and REFINEMENTS[name]['cost'] == int(row['products']):
        plan = REFINEMENTS[name]
        _, source = g.seed(PENCILS / 'start' / plan['source'])
    else:
        plan = PLANS[name]
        source = outer(plan['source']) if 'source' in plan else inner((3,4,9))
    terms, sizes = g.rotated(source, plan)
    dims = tuple(plan['dims'])
    groups = plan['groups']
    used = {i for _, *ids in groups for i in ids}
    assert len(used) == sum(len(group) - 1 for group in groups)
    units = groups + [[None, i] for i in range(len(terms)) if i not in used]
    result = []
    for axis, *ids in units:
        block, _ = g.merge([terms[i] for i in ids], axis, [sizes[i] for i in ids],
                           plan['base'], dims, lookup=inner)
        result.extend(block)
    assert len(result) == plan['cost'] == int(row['products'])
    assert g.norm(dims) == g.shape(name)
    result = g.permute(result, dims, g.norm(dims))
    if 'source' not in plan:
        result, den = g.optimize(result)
        assert den == int(row['denominator_lcm'])
    with tempfile.TemporaryDirectory() as work:
        p = Path(work) / 'result.json.gz'
        g.emit(p, g.shape(name), result)
        digest = hashlib.sha256(g.gzip.decompress(p.read_bytes())).hexdigest()
    assert digest == row['json_sha256'], name
    assert digest == hashlib.sha256(g.gzip.decompress((REPO / row['json']).read_bytes())).hexdigest()
    print(name, len(result), 'OK', flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('formats', nargs='*')
    parser.add_argument('--jobs', type=int, default=1)
    args = parser.parse_args()
    with (HERE / 'files.csv').open() as f:
        rows = {r['format']: r for r in csv.DictReader(f)}
    assert len(rows) == 56 and rows.keys() == PLANS.keys()
    if not args.formats:
        for path in sorted(PENCILS.glob('*.json.gz')):
            outer(path.stem)
            print('Outer', path.stem, 'OK', flush=True)
    with (HERE / 'refinements.csv').open() as f:
        revisions = {r['format']: r for r in csv.DictReader(f)}
    assert len(revisions) == 2 and revisions.keys() == REFINEMENTS.keys()
    jobs = [rows[f] for f in args.formats] if args.formats else list(rows.values())
    jobs.extend(r for f, r in revisions.items() if not args.formats or f in args.formats)
    if args.jobs == 1:
        for row in jobs:
            build(row)
    else:
        with ProcessPoolExecutor(args.jobs) as pool:
            list(pool.map(build, jobs))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O')
    main()

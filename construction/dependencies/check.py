"""Reproduce the exact rank survey and check every elementary elimination."""
import argparse
import csv
import gzip
import hashlib
import json
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction
from functools import lru_cache
from math import gcd, lcm
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def require(test, message):
    if not test:
        raise ValueError(message)


@lru_cache(maxsize=16384)
def scalar(x):
    return x if type(x) is int else Fraction(x)


def read(path, digest):
    data = (ROOT / path).read_bytes()
    if path.endswith('.gz'):
        data = gzip.decompress(data)
    require(hashlib.sha256(data).hexdigest() == digest, path)
    doc = json.loads(data)
    del data
    return {i: tuple({j: scalar(v) for j, v in enumerate(row) if v} for row in rows)
            for i, rows in enumerate(zip(doc['u'], doc['v'], doc['w'], strict=True), 1)}


def primitive(v):
    if not v:
        return ()
    factor = gcd(*v.values())
    if v[min(v)] < 0:
        factor = -factor
    return tuple((i, x // factor) for i, x in sorted(v.items()))


def line(row):
    d = lcm(*(x.denominator for x in row.values()))
    return primitive({i: x.numerator*(d//x.denominator) for i, x in row.items()})


def rank(rows):
    basis = {}
    for v in rows:
        row = dict(v)
        while row:
            j = min(row)
            if j not in basis:
                basis[j] = row
                break
            ref = basis[j]
            a, b = row[j], ref[j]
            new = {k: y*b for k, y in row.items()}
            for k, y in ref.items():
                new[k] = new.get(k, 0) - a*y
            row = dict(primitive({k: y for k, y in new.items() if y}))
    return len(basis)


def survey(job):
    key, path, digest, count, expected = job
    terms = read(path, digest)
    require(len(terms) == count, key)
    rows = [tuple(line(row) for row in t) for t in terms.values()]
    del terms
    tests = hits = 0
    for h in range(3):
        groups = defaultdict(list)
        for t in rows:
            groups[t[h]].append(t)
        for group in groups.values():
            if len(group) < 2:
                continue
            for g in range(3):
                if g == h:
                    continue
                tests += 1
                hits += rank(t[g] for t in group) < len(group)
    require((expected is None and hits == 0) or (tests, hits) == expected,
            f'{key} found {tests} tests, {hits} dependent groups/factors')
    return tests, hits


def add(target, row, scale):
    for k, v in row.items():
        new = target.get(k, 0) + scale*v
        if new:
            target[k] = new
        else:
            target.pop(k, None)


def apply(terms, op):
    # For every surviving i the added component is s_i times factor X_j.
    # Check H_i = c_i H_j and G_j = sum_i s_i c_i G_i exactly.
    h = 'uvw'.index(op['shared'])
    g = 'uvw'.index(op['dependent'])
    require(h != g and not op['zero'], op)
    ref = terms.pop(op['removed'])
    residual = ref[g].copy()
    pos = min(ref[h])
    for i, factor in op['updates'].items():
        row = terms[int(i)]
        ratio = Fraction(row[h][pos], ref[h][pos])
        require(row[h] == {a: v*ratio for a, v in ref[h].items()}, op)
        scale = Fraction(factor)
        add(residual, row[g], -scale*ratio)
        add(row[3-h-g], ref[3-h-g], scale)
    require(not residual, op)


def replay(index):
    certificates = json.loads((HERE/'eliminations.json').read_bytes())
    for k, rec in certificates.items():
        terms = read(rec['input'], rec['sha256'])
        require(len(terms) == rec['before'], k)
        for step in rec['steps']:
            apply(terms, step)
        target = index[k]
        # Keep the original result of an elimination available after a later improvement.
        if target['rank'] != rec['after']:
            import sys
            sys.path.insert(0, str(ROOT))
            from verify import mmc_filename
            require(target['rank'] < rec['after'], k)
            name = mmc_filename(*map(int,k.split('x')), rec['after'])
            path = 'schemes/' + name
        else:
            path = target['path']
        expected = read(path, rec['result_sha256'])
        require(len(terms) == rec['after'] == len(expected), k)
        require(list(terms.values()) == list(expected.values()), k)
        print(k, rec['before'], '->', rec['after'], flush=True)
    print('Verified', len(certificates), 'certificates and',
          sum(len(r['steps']) for r in certificates.values()), 'term eliminations.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--survey', choices=('original', 'current'))
    parser.add_argument('--jobs', type=int, default=1)
    args = parser.parse_args()
    idx = json.loads((ROOT/'matmulcatalog-index.json').read_bytes())
    index = {'x'.join(map(str, r['format'])): r for r in idx['schemes']}
    if not args.survey:
        replay(index)
        return
    if args.survey == 'original':
        with (HERE/'survey.csv').open() as f:
            jobs = [(r['format'], r['input'], r['json_sha256'], int(r['initial']),
                     (int(r['tests']), int(r['dependent_groups_and_factors'])))
                    for r in csv.DictReader(f)]
    else:
        jobs = [(k, r['path'], r.get('json_sha256', r['sha256']), r['rank'], None)
                for k, r in index.items()]
    jobs.sort(key=lambda t: -t[3])
    with ProcessPoolExecutor(args.jobs) as pool:
        results = list(pool.map(survey, jobs))
    print(len(results), 'schemes,', sum(t for t, _ in results), 'rank tests,',
          sum(h for _, h in results), 'dependent groups/factors.')


if __name__ == '__main__':
    main()

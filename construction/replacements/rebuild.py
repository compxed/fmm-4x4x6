"""Reconstruct ordered schemes by inserting entire rectangular products."""
import argparse
import csv
import gzip
import hashlib
import json
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PLAN = json.loads((HERE / 'plan.json').read_bytes())
RELATIONS = json.loads((HERE / 'relations.json').read_bytes())
AXES = ((0, 1), (1, 2), (0, 2))


def source(filename):
    data = (ROOT / filename).read_bytes()
    if hashlib.sha256(data).hexdigest() != PLAN['inputs'][filename]:
        raise ValueError(f'Unexpected input {filename}')
    return json.loads(gzip.decompress(data) if filename.endswith('.gz') else data)


def positions(pair, dims, target, perm, offset):
    """Map row-major U,V and column-major W through a permutation and shift."""
    x, y = AXES[pair]
    a, b = perm[x], perm[y]
    out = AXES.index(tuple(sorted((a, b))))
    pos = []
    for h in range(dims[x] * dims[y]):
        if pair == 2:
            j, i = divmod(h, dims[x])
        else:
            i, j = divmod(h, dims[y])
        i += offset[a]
        j += offset[b]
        if a > b:
            i, j = j, i
        low, high = AXES[out]
        pos.append(j * target[low] + i if out == 2 else i * target[high] + j)
    return 'uvw'[out], target[a] * target[b], pos


def eliminate(data, step):
    """Certify each rational relation, then absorb the pivot into the third factor."""
    pair = step['pair'].lower()
    x, y = pair
    z, = set('uvw') - set(pair)
    rows = {int(p): {int(i): Fraction(c) for i, c in row.items()}
            for p, row in step['rows'].items()}
    keep = data[z]
    for pivot, row in rows.items():
        if row.get(pivot) != 1 or row.keys() & rows.keys() != {pivot}:
            raise ValueError(f'Bad pivot {pivot}')
        total = defaultdict(int)
        for t, c in row.items():
            if not 0 <= t < data['m']:
                raise ValueError(t)
            right = [(j, Fraction(v)) for j, v in enumerate(data[y][t]) if v]
            for i, v in enumerate(data[x][t]):
                if v:
                    scale = c * Fraction(v)
                    for j, w in right:
                        total[i, j] += scale * w
        if any(total.values()):
            raise ValueError(f'Invalid {pair} relation at product {pivot}')
        for t, c in row.items():
            if t != pivot:
                for j, value in enumerate(data[z][pivot]):
                    if value:
                        n = Fraction(keep[t][j]) - c * Fraction(value)
                        keep[t][j] = n.numerator if n.denominator == 1 else str(n)
    ids = [t for t in range(data['m']) if t not in rows and any(keep[t])]
    return {'n': data['n'], 'm': len(ids),
            **{k: [data[k][t] for t in ids] for k in 'uvw'}}


def reduced(name, data):
    for step in RELATIONS.get(name, []):
        data = eliminate(data, step)
    return data


def replace(dst, step):
    src = source(step['weights'])
    dims = src['n']
    a, b = step['start'], step['end']
    perm, shift = step['axes'], step['offset']
    if (dims != list(map(int, step['base'].split('x'))) or src['m'] != b - a
            or sorted(perm) != [0, 1, 2] or min(shift) < 0
            or any(dims[h] + shift[k] > dst['n'][k] for h, k in enumerate(perm))):
        raise ValueError(step)
    src = reduced(step['base'], src)
    for h, key in enumerate('uvw'):
        out, width, pos = positions(h, dims, dst['n'], perm, shift)
        rows = []
        for row in src[key]:
            values = [0] * width
            for i, x in zip(pos, row, strict=True):
                values[i] = x
            rows.append(values)
        dst[out][a:b] = rows
    dst['m'] += src['m'] - (b - a)


def initial(name):
    plan = PLAN['schemes'][name]
    dst = source(plan['source'])
    if dst['n'] != list(map(int, name.split('x'))) or dst['m'] != plan['products']:
        raise ValueError(name)
    end = 0
    for step in plan['blocks']:
        if not end <= step['start'] < step['end'] <= dst['m']:
            raise ValueError('Overlapping or invalid blocks')
        end = step['end']
    # Coordinates in the plan refer to the unmodified source.
    for step in reversed(plan['blocks']):
        replace(dst, step)
    dst = reduced(name, dst)
    return {k: dst[k] for k in ('n', 'm', 'u', 'v', 'w')}


def encode(obj):
    return (json.dumps(obj, separators=(',', ':')) + '\n').encode('ascii')


def run(job):
    row, folder = job
    name = row['format']
    result = initial(name)
    if result['m'] != int(row['products']):
        raise ValueError(f'Product count mismatch for {name}')
    raw = encode(result)
    if hashlib.sha256(raw).hexdigest() != row['json_sha256']:
        raise ValueError(f'JSON mismatch for {name}')
    if folder:
        path = folder / Path(row['json']).with_suffix('').name
        path.write_bytes(raw)
    return name, result['m']


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('formats', nargs='*', help='such as 6x19x22 or 22x23x29')
    parser.add_argument('--jobs', type=int, default=2)
    parser.add_argument('--out', type=Path, help='also write uncompressed MMC JSON')
    args = parser.parse_args()
    with (HERE / 'results.csv').open() as f:
        rows = {r['format']: r for r in csv.DictReader(f)}
    if rows.keys() != PLAN['schemes'].keys():
        raise ValueError('Plan and results cover different sets of formats')
    if args.out:
        args.out.mkdir(parents=True, exist_ok=True)
    jobs = [(rows[n], args.out) for n in args.formats or rows]
    with ProcessPoolExecutor(args.jobs) as executor:
        for name, count in executor.map(run, jobs):
            print(f'{name} {count} OK', flush=True)


if __name__ == '__main__':
    main()

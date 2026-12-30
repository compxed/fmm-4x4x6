"""Plan a multiplication at any positive width and optionally export its MMC JSON."""
import argparse
import csv
import gzip
import json
from functools import lru_cache
from itertools import chain, repeat
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]


def read(name):
    with (HERE / name).open(encoding='utf-8') as f:
        return list(csv.DictReader(f))


def plan(profile, n):
    if n < 1:
        raise ValueError('Width must be positive')
    meta = {r['profile']: r for r in read('profiles.csv')}[profile]
    a, b, t, v = (int(meta[k]) for k in ('a', 'b', 'period', 'period_cost'))
    q, j = divmod(n, t)
    row = next(r for r in read('residues.csv')
               if r['profile'] == profile and int(r['residue']) == j)
    widths = list(map(int, row['widths'].split('+'))) if j else []
    blocks = set(meta['blocks'].split())
    paths = {int(r['width']): REPO / r['json'] for r in read('blocks.csv')
             if r['block'] in blocks}
    if sum(widths) != j or len(paths) != len(blocks):
        raise ValueError('Inconsistent residue or block list')
    return a, b, t, q, widths, q*v + int(row['cost']), paths


@lru_cache(maxsize=8)
def load(path):
    with gzip.open(path, 'rt') as f:
        return json.load(f)


def export(profile, n, path):
    """Stream rows so the full expanded matrices never have to fit in memory."""
    a, b, t, q, widths, m, paths = plan(profile, n)
    opener = gzip.open if path.suffix == '.gz' else open
    with opener(path, 'wt', encoding='ascii') as f:
        f.write('{"n":[%d,%d,%d],"m":%d' % (a, b, n, m))
        for key in 'uvw':
            f.write(',"%s":[' % key)
            count = offset = 0
            for w in chain(repeat(t, q), widths):
                block = load(paths[w])
                if block['n'] != [a, b, w]:
                    raise ValueError(f'Unexpected dimensions in {paths[w]}')
                for row in block[key]:
                    if count:
                        f.write(',')
                    if key == 'v':  # B is row-major.
                        target = [0] * (b*n)
                        for j in range(b):
                            start = j*n + offset
                            target[start:start+w] = row[j*w:(j+1)*w]
                    elif key == 'w':  # C is column-major.
                        target = [0] * (a*offset) + row + [0] * (a*(n-w-offset))
                    else:
                        target = row
                    f.write(json.dumps(target, separators=(',', ':')))
                    count += 1
                offset += w
            if (count, offset) != (m, n):
                raise ValueError('Inconsistent total rank or width')
            f.write(']')
        f.write('}\n')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('profile', choices=[r['profile'] for r in read('profiles.csv')])
    parser.add_argument('n', type=int)
    parser.add_argument('--out', type=Path)
    args = parser.parse_args()
    if args.n < 1:
        parser.error('n must be positive')
    a, b, t, q, widths, m, _ = plan(args.profile, args.n)
    print(f'{a}x{b}x{args.n}    {m} products    period width {t} repeated {q} times    remainder {widths}')
    if args.out:
        if not args.out.name.endswith(('.json', '.json.gz')):
            parser.error('Choose .json or .json.gz')
        export(args.profile, args.n, args.out)

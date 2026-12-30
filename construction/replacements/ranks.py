"""Recompute the three pair ranks of each selection modulo 1,000,000,007."""
import argparse
import csv
import hashlib
import subprocess
import sys
from array import array
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(REPO))
from verify import coefficient, mmc_rows

PRIME = 1_000_000_007


@lru_cache(None)
def reduce_value(x):
    q = coefficient(str(x))
    return q.numerator * pow(q.denominator, -1, PRIME) % PRIME


def run(job):
    row, certificate, kernel = job
    name = row['format']
    a, b, c = map(int, name.split('x'))
    t = int(row['products'])
    path = REPO / row['json']
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    if digest != certificate['sha256'] or digest != row['sha256']:
        raise ValueError(f'Checksum mismatch for {name}')
    terms = list(mmc_rows(path, a, b, c, t))
    buf = array('I', [t, a*b, b*c, a*c])
    if buf.itemsize != 4 or len(terms) != t:
        raise ValueError('Unexpected word size or term count')
    for k in range(3):
        for tri in terms:
            pos = len(buf)
            buf.append(0)
            for i, x in enumerate(tri[k]):
                if x and (v := reduce_value(x)):
                    buf.extend((i, v))
            buf[pos] = (len(buf) - pos - 1) // 2
    raw = subprocess.check_output([kernel], input=buf.tobytes())
    ranks = list(map(int, raw.split()))
    stored = [int(certificate[key]) for key in ('products', 'UV', 'VW', 'WU', 'prime')]
    if ranks != [t, t, t] or stored != [t, *ranks, PRIME]:
        raise ValueError(f'Failed rank check for {name} with ranks {ranks}')
    return name, *ranks


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('formats', nargs='*')
    parser.add_argument('--jobs', type=int, default=2)
    parser.add_argument('--kernel', required=True, type=Path)
    release = parser.add_mutually_exclusive_group()
    release.add_argument('--two-periods', dest='release', action='store_const', const=('two_periods', 51),
                         help='check the 51 cyclic schemes and sums')
    release.add_argument('--interpolation-pairs', dest='release', action='store_const',
                         const=('interpolation_pairs', 74), help='check the aligned blocks and sums')
    release.add_argument('--pair-reductions', dest='release', action='store_const', const=('pair_reductions', 64),
                         help='check the 64 pair reductions and block constructions')
    args = parser.parse_args()
    folder, count = args.release or ('replacements', 215)
    directory = HERE.parent / folder
    with (directory / 'results.csv').open() as f:
        rows = {r['format']: r for r in csv.DictReader(f)}
    with (directory / 'independence.csv').open() as f:
        certificates = {r['format']: r for r in csv.DictReader(f)}
    if len(rows) != count or rows.keys() != certificates.keys():
        raise ValueError('Incomplete set of certificates')
    jobs = [(rows[n], certificates[n], args.kernel.resolve()) for n in args.formats or rows]
    print('format,UV,VW,WU')
    with ProcessPoolExecutor(args.jobs) as executor:
        for record in executor.map(run, jobs):
            print(*record, sep=',', flush=True)


if __name__ == '__main__':
    main()

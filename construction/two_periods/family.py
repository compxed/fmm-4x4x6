"""Plan 3x12xn over Z[1/2] and optionally write its dense MMC coefficients."""
import argparse
import csv
import gzip
import hashlib
import json
from functools import lru_cache
from itertools import chain, repeat
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PERIOD = 104
with (HERE / 'family/bases.csv').open() as stream:
    BASES = {int(row['width']): row for row in csv.DictReader(stream)}


@lru_cache(None)
def residues():
    """Choose a minimum-cost sum of the supplied widths for each residue."""
    table = [(0, ())]
    for n in range(1, PERIOD):
        table.append(min((table[n-j][0] + int(row['products']), table[n-j][1] + (j,))
                         for j, row in BASES.items() if j <= n))
    return table


def plan(n):
    if n < 1:
        raise ValueError('Width must be positive')
    q, remainder = divmod(n, PERIOD)
    tail, widths = residues()[remainder]
    cost = q * int(BASES[PERIOD]['products']) + tail
    if cost > 25*n + 42:
        raise ValueError('Cost exceeds the family bound')
    return cost, q, widths


@lru_cache(None)
def load(width):
    row = BASES[width]
    raw = (ROOT / row['json']).read_bytes()
    if hashlib.sha256(raw).hexdigest() != row['sha256']:
        raise ValueError(f'Checksum mismatch for width {width}')
    data = json.loads(gzip.decompress(raw))
    if data['n'] != [3, 12, width] or data['m'] != int(row['products']):
        raise ValueError(f'Invalid block for width {width}')
    return data


def embed(row, key, start, width, n):
    """Shift the column interval in row-major V and column-major W."""
    if key == 'u':
        return row
    if key == 'w':
        return [0] * (3*start) + row + [0] * (3*(n-start-width))
    out = [0] * (12*n)
    for i in range(12):
        pos = i*n + start
        out[pos:pos+width] = row[i*width:(i+1)*width]
    return out


def write_json(n, path):
    """Stream rows so memory for the generated file grows linearly with n."""
    count, q, widths = plan(n)
    for width in set(widths) | ({PERIOD} if q else set()):
        load(width)
    opener = gzip.open if path.suffix == '.gz' else open
    with opener(path, 'wt', encoding='ascii') as stream:
        stream.write('{"n":[3,12,%d],"m":%d' % (n, count))
        for key in 'uvw':
            stream.write(',"%s":[' % key)
            start = seen = 0
            for width in chain(repeat(PERIOD, q), widths):
                for row in load(width)[key]:
                    if seen:
                        stream.write(',')
                    values = embed(row, key, start, width, n)
                    stream.write(json.dumps(values, separators=(',', ':')))
                    seen += 1
                start += width
            if (start, seen) != (n, count):
                raise ValueError('Incorrect assembly')
            stream.write(']')
        stream.write('}\n')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('n', type=int, help='positive output width')
    parser.add_argument('--out', type=Path, help='write .json or .json.gz')
    args = parser.parse_args()
    if args.n < 1:
        parser.error('n must be positive')
    count, q, widths = plan(args.n)
    print(f'3x12x{args.n} in {count} products, {q} full periods, remaining widths {list(widths)}')
    if args.out:
        if not args.out.name.endswith(('.json', '.json.gz')):
            parser.error('expected a .json or .json.gz file')
        write_json(args.n, args.out)


if __name__ == '__main__':
    main()

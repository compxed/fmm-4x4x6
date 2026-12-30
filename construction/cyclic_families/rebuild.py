"""Reproduce the cyclic blocks and the three selected schemes coefficient by coefficient."""
import argparse
import json
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from construction.cyclic_families.family import export, load, read
from construction.two_periods.rebuild import direct


def width_one(a, b):
    out = dict(n=[a, b, 1], m=a*b, u=[], v=[], w=[])
    for i in range(a):
        for j in range(b):
            for key, size, pos in (('u', a*b, i*b+j), ('v', b, j), ('w', a, i)):
                row = [0] * size
                row[pos] = 1
                out[key].append(row)
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--pair-kernel', type=Path, help='also recompute the pair ranks')
    args = parser.parse_args()
    plans = json.loads((HERE / 'plans.json').read_bytes())
    blocks = {r['block']: r for r in read('blocks.csv') if r['method'] in ('cut', 'full', 'naive')}
    if plans.keys() != blocks.keys() or len(plans) != 234:
        raise ValueError('Incomplete set of cyclic blocks')
    for name, plan in plans.items():
        row = blocks[name]
        a, b, n = (int(row[k]) for k in ('a', 'b', 'width'))
        result = width_one(a, b) if plan['kind'] == 'naive' else direct((a, b, n), plan)
        if result != load(HERE.parents[1] / row['json']):
            raise ValueError(f'Block differs from plan for {name}')
    print('Rebuilt', len(plans), 'cyclic and width-one blocks', flush=True)
    with TemporaryDirectory() as tmp:
        for row in read('results.csv'):
            a, b, n = map(int, row['format'].split('x'))
            dest = Path(tmp) / Path(row['json']).name
            export(f'{a}x{b}-ZT', n, dest)
            if load(dest) != load(HERE.parents[1] / row['json']):
                raise ValueError(f'Family export differs for {dest.name}')
            print('Rebuilt', dest.name, flush=True)
    if args.pair_kernel:
        from construction.replacements.ranks import run
        certs = {r['block']: r for r in read('pair_ranks.csv')}
        if certs.keys() != blocks.keys():
            raise ValueError('Incomplete set of rank certificates')
        for name, row in blocks.items():
            shape = 'x'.join(row[k] for k in ('a', 'b', 'width'))
            run((dict(row, format=shape), certs[name], args.pair_kernel.resolve()))
        print('Checked all three pair ranks for', len(certs), 'blocks')


if __name__ == '__main__':
    main()

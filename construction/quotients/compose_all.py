"""Reproduce all 154 coefficient files in each of the three encodings."""
import argparse
import csv
import gzip
import hashlib
import json
from pathlib import Path
import sys
import tempfile

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(REPO / 'construction'))
sys.path.insert(0, str(REPO / 'construction' / 'block_sums'))
import compose
from encode_blocks import export, read


def run(out):
    plan = json.loads((HERE / 'plan.json').read_bytes())
    compose.expand.cache_clear()
    compose.NODES = plan['nodes']
    with (HERE / 'results.csv').open() as src:
        rows = list(csv.DictReader(src))
    if [r['format'] for r in rows] != plan['targets']:
        raise ValueError('Plan and release cover different targets')
    with tempfile.TemporaryDirectory() as d:
        for record in rows:
            fmt = record['format']
            props = compose.emit(fmt, Path(d))
            tmp = Path(d) / Path(props['json']).name
            raw = tmp.read_bytes()
            tmp.unlink()
            if (props['products'] != int(record['products'])
                    or props['denominator_lcm'] != int(record['denominator_lcm'])
                    or props['class'] != record['coefficient_class']):
                raise ValueError(fmt)
            files = [(props['json'], raw)] + export(raw)
            for label, (name, data) in zip(('json', 'txt', 'maple'), files, strict=True):
                target = name + '.gz'
                if record[label].startswith('construction/quotients/original/'):
                    target = 'construction/quotients/original/' + target
                if (record[label] != target
                        or hashlib.sha256(data).hexdigest() != record[label+'_sha256']):
                    raise ValueError(f'Unexpected file or checksum for {target}')
                if out:
                    f = out / target
                    f.parent.mkdir(exist_ok=True, parents=True)
                    if f.exists() and read(f) != data:
                        raise ValueError(f'Different content at {target}')
                    f.write_bytes(gzip.compress(data, compresslevel=5, mtime=0))
                elif read(REPO / target) != data:
                    raise ValueError(target)
            print(fmt, props['products'], props['denominator_lcm'], flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, help='write the files in a separate directory')
    run(parser.parse_args().out)

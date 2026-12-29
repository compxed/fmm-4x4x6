"""Reproduce the block sums and tensor products from plan.json."""
import argparse
import gzip
import hashlib
import json
from fractions import Fraction
from functools import lru_cache
from itertools import permutations, product
from math import lcm
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PLAN = json.loads((HERE / 'plan.json').read_bytes())
NODES = PLAN['nodes']
AXES = ((0, 1), (1, 2), (0, 2))


def dims(fmt):
    return tuple(map(int, fmt.split('x')))


@lru_cache(maxsize=16384)
def scalar(x):
    return x if type(x) is int else Fraction(x)


def read_leaf(fmt, record):
    path = ROOT / record['path']
    raw = path.read_bytes()
    if path.suffix == '.gz':
        raw = gzip.decompress(raw)
    if hashlib.sha256(raw).hexdigest() != record['sha256']:
        raise ValueError(f'Input checksum mismatch for {fmt}')
    m, k, n = dims(fmt)
    if record['op'] == 'text':
        for line in raw.decode('ascii').splitlines():
            values = line.split()
            if len(values) != m*k+k*n+m*n:
                raise ValueError(path)
            a, b = m*k, m*k+k*n
            yield tuple({divmod(i, width): scalar(v) for i, v in enumerate(row) if v != '0'}
                        for row, width in ((values[:a], k), (values[a:b], n), (values[b:], n)))
        return
    doc = json.loads(raw)
    if doc['n'] != [m, k, n] or doc['m'] != record['rank'] or doc.get('z2'):
        raise ValueError(path)
    for j in range(doc['m']):
        out = []
        for h, width in zip('uvw', (k, n, m)):
            if h in doc:
                row = doc[h][j]
                if row and isinstance(row[0], dict):
                    # Some inputs use explicit index/value pairs inside each row.
                    indices = [item['index'] for item in row]
                    size = {'u':m*k, 'v':k*n, 'w':m*n}[h]
                    if len(set(indices)) != len(indices) or any(
                            type(i) is not int or not 0 <= i < size for i in indices):
                        raise ValueError(f'Invalid sparse index in {fmt}')
                    entries = ((item['index'], item['value']) for item in row)
                else:
                    entries = enumerate(row)
            else:
                row = doc[h+'_sparse'][str(j)]
                entries = zip(row['i'], row['c'], strict=True)
            out.append({(divmod(i, width)[::-1] if h == 'w' else divmod(i, width)): scalar(x)
                        for i, x in entries if x})
        yield tuple(out)


def orient(term, order, offset=(0, 0, 0)):
    out = []
    for i, j in AXES:
        a, b = order[i], order[j]
        h = AXES.index(tuple(sorted((a, b))))
        out.append({(p[int(a > b)]+offset[i], p[int(a < b)]+offset[j]): x
                    for p, x in term[h].items()})
    return tuple(out)


def seven():
    # The Strassen identities. Each signed entry is a one-based row-major position.
    triples = [((1,4),(1,4),(1,4)), ((3,4),(1,),(3,-4)), ((1,),(2,-4),(2,4)),
               ((4,),(3,-1),(1,3)), ((1,2),(4,),(-1,2)), ((3,-1),(1,2),(4,)),
               ((2,-4),(3,4),(1,))]
    for triple in triples:
        yield tuple({divmod(abs(i)-1, 2): (1 if i>0 else -1) for i in row} for row in triple)


def tensor(left, right, widths, shape):
    return tuple({(u*widths[i]+x, v*widths[j]+y): s*t
                  for (u,v), s in a.items() for (x,y), t in b.items()
                  if u*widths[i]+x < shape[i] and v*widths[j]+y < shape[j]}
                 for (i,j), a, b in zip(AXES, left, right))


def terms(fmt):
    node = NODES[fmt]
    shape = dims(fmt)
    op = node['op']
    if op in ('text','published','download'):
        yield from read_leaf(fmt, node)
    elif op == 'classic':
        for i,j,k in product(*map(range, shape)):
            yield ({(i,j):1}, {(j,k):1}, {(i,k):1})
    elif op == 'seven':
        yield from seven()
    elif op == 'partial':
        # Strassen with row blocks of lengths 3 and 2. A product needs
        # only two rows if its U or its W is supported on the bottom block.
        if shape != (5,8,10):
            raise ValueError(fmt)
        for left in seven():
            short = any(all(i == 1 for i,j in left[h]) for h in (0,2))
            for right in expand('2x4x5' if short else '3x4x5'):
                yield tensor(left, right, (3,4,5), shape)
    elif op in ('sum','mul'):
        a, b = node['args']
        for left, right in product(permutations(range(3)), repeat=2):
            u, v = [tuple(dims(key)[i] for i in perm)
                    for key, perm in ((a, left), (b, right))]
            if op == 'mul':
                if tuple(x*y for x,y in zip(u,v)) == shape:
                    for s in expand(a):
                        for t in expand(b):
                            yield tensor(orient(s,left), orient(t,right), v, shape)
                    return
            else:
                for axis in range(3):
                    if all((u[h]+v[h] if h == axis else u[h] if u[h] == v[h] else -1)
                           == shape[h] for h in range(3)):
                        for t in expand(a):
                            yield orient(t, left)
                        offset = tuple(u[h] if h == axis else 0 for h in range(3))
                        for t in expand(b):
                            yield orient(t, right, offset)
                        return
        raise ValueError(fmt)
    else:
        raise ValueError(op)


@lru_cache(maxsize=32)
def expand(fmt):
    result = list(terms(fmt))
    if len(result) != NODES[fmt]['rank']:
        raise ValueError(fmt)
    return result


def emit(fmt, out=None):
    size = dims(fmt)
    items = expand(fmt)
    data = bytearray(('{\n  "n": '+json.dumps(size)+',\n  "m": '+str(len(items))).encode())
    den = maxnum = 1
    for h,(a,b) in enumerate(AXES):
        data.extend((',\n  "'+'uvw'[h]+'": [\n').encode())
        for j,term in enumerate(items):
            row = ['0']*(size[a]*size[b])
            for (p,q),x in term[h].items():
                row[p*size[b]+q if h<2 else q*size[a]+p] = str(x) if x.denominator==1 else '"'+str(x)+'"'
                den = lcm(den, x.denominator)
                maxnum = max(maxnum, abs(x.numerator))
            if j:
                data.extend(b',\n')
            data.extend(('    ['+','.join(row)+']').encode())
        data.extend(b'\n  ]')
    data.extend(b'\n}\n')
    cls = 'Q' if den > 1 else 'Z' if maxnum > 1 else 'ZT'
    filename = f'{fmt}_m{len(items)}_{cls}.json'
    if out:
        out.mkdir(exist_ok=True,parents=True)
        (out/filename).write_bytes(data)
    elif gzip.decompress((ROOT/'schemes'/(filename+'.gz')).read_bytes()) != data:
        raise ValueError(f'Output mismatch for {fmt}')
    return {'format':fmt,'products':len(items),'class':cls,'sha256':hashlib.sha256(data).hexdigest(),
            'json':'schemes/'+filename,'denominator_lcm':den}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path)
    parser.add_argument('formats',nargs='*')
    args = parser.parse_args()
    for key in args.formats or PLAN['targets']:
        print(json.dumps(emit(key,args.out)),flush=True)

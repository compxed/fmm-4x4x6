"""Export the dense MMC schemes to row-major TXT and Lille Maple triads."""
import argparse
import gzip
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    data = path.read_bytes()
    return gzip.decompress(data) if path.suffix == '.gz' else data


def matrix(a, b, values):
    return f'Matrix({a}, {b}, [[' + '],['.join(
        ','.join(values[j:j+b]) for j in range(0, a*b, b)) + ']])'


def export(raw):
    obj = json.loads(raw)
    m, k, n = obj['n']
    r = obj['m']
    plain = bytearray()
    maple = bytearray()
    for label, a, b in (('A',m,k), ('B',k,n), ('C',n,m)):
        syms = [f'{label}_{i+1}_{j+1}' for i in range(a) for j in range(b)]
        maple.extend((label + ':=' + matrix(a, b, syms) + ':\n').encode())
    maple.extend(b'Tensor:=TriadSet([')
    # Avoid reformatting the same small integers in every dense entry.
    tokens = {x:str(x) for x in range(-32,33)}
    for rows in (obj['u'],obj['v'],obj['w']):
        if len(rows) != r:
            raise ValueError('wrong number of rows')
        for row in rows:
            tokens.update(dict.fromkeys(row))
    tokens = {x:str(x) for x in tokens}
    take = tokens.__getitem__
    for j,(u,v,w) in enumerate(zip(obj['u'],obj['v'],obj['w'],strict=True)):
        if (len(u),len(v),len(w)) != (m*k,k*n,m*n):
            raise ValueError('row width mismatch')
        u,v,w = (list(map(take,x)) for x in (u,v,w))
        row = u + v
        for i in range(m):
            row.extend(w[i::m])
        plain.extend((' '.join(row)+'\n').encode())
        if j:
            maple.extend(b', ')
        a,b,c = matrix(m,k,u),matrix(k,n,v),matrix(n,m,w)
        maple.extend(f'Triad([{a}, {b}, {c}])'.encode())
    maple.extend(b']):\n')
    maple.extend(('map(expand,A.B-add(LinearAlgebra:-Trace(LinearAlgebra:-Transpose(op([1,i,1,1],Tensor)).A)'
                  '*LinearAlgebra:-Trace(LinearAlgebra:-Transpose(op([1,i,1,2],Tensor)).B)'
                  f'*LinearAlgebra:-Transpose(op([1,i,1,3],Tensor)),i=1..{r}));\n').encode())
    fmt = f'{m}x{k}x{n}'
    return [(f'schemes/{fmt}_{r}.txt',plain), (f'catalogue/maple/{fmt}_rank{r}_tensor.mpl',maple)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('formats',nargs='*',help='e.g. 3x10x23')
    parser.add_argument('--out',type=Path,help='write plain files instead of comparing')
    args=parser.parse_args()
    idx=json.loads((ROOT/'matmulcatalog-index.json').read_bytes())
    files={'x'.join(map(str,e['format'])):ROOT/e['path'] for e in idx['schemes']}
    for fmt in args.formats or files:
        path=files[fmt]
        for name,raw in export(read(path)):
            if path.parent.name in ('variants', 'rebuilt', 'reduced', 'balanced', 'paired_blocks', 'frames', 'cyclic_windows',
                                    'rectangular_windows', 'window_derivatives', 'odd_windows', 'window_cuts', 'diagonal',
                                    'cyclic_cuts', 'integer_layers', 'linear_graphs', 'dual_blocks', 'boundary_geometry', 'secants',
                                    'subspaces', 'intersections'):
                name = str(Path(name).parent / path.parent.name / Path(name).name)
            if args.out:
                p=args.out/name
                p.parent.mkdir(parents=True,exist_ok=True)
                p.write_bytes(raw)
            elif read(ROOT/(name+('.gz' if path.suffix=='.gz' else ''))) != raw:
                raise ValueError(name)
        print(fmt,flush=True)


if __name__ == '__main__':
    main()

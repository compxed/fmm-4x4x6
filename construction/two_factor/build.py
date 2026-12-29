"""Generate five exact schemes from three input files. Python 3.10+."""
import argparse
from fractions import Fraction as F
from functools import lru_cache
import hashlib
import itertools
import json
from math import gcd, lcm, prod
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE.parent))
from encode_blocks import export, read

SOURCES = {
    'scheme_4x4x16_rank184.txt': 'de0d7e333141daf36a7eaee5aafb1515297f6b076463b974f1eb42e5059840c1',
    '4x4x9_104.txt': '64ba90e0411db10d505fd5132bd9d5e8342cc6eaf9c75a70b62d25867fd4d3c6',
    '4x4x10_115.txt': '490b683c08543f21bad5aa48a4ce018122b39119dee141465ae4f633b8dd636a',
}


def source(filename,n,r):
    raw=(HERE.parent/'seeds'/filename).read_bytes()
    if hashlib.sha256(raw).hexdigest()!=SOURCES[filename]:
        raise ValueError(f'Source hash mismatch: {filename}')
    result=[]
    for line in raw.decode('ascii').splitlines():
        if line.startswith('#') or not line.strip():
            continue
        row=list(map(F,line.replace('|',' ').split()))
        if len(row)!=16+8*n:
            raise ValueError('Bad input width')
        result.append((row[:16],row[16:16+4*n],row[16+4*n:]))
    if len(result)!=r:
        raise ValueError('Bad product count')
    return result


def primitive(row):
    d=lcm(*(x.denominator for x in row))
    a=[x.numerator*(d//x.denominator) for x in row]
    g=gcd(*a)
    if not g:
        raise ValueError('Zero factor')
    return F(g,d),[v//g for v in a]


@lru_cache(None)
def options(d,bound):
    div=[a for a in range(1,bound+1) if bound%a==0 and d%a==0]
    return [t for t in itertools.product(div,repeat=3) if prod(t)==d]


def balance(terms,bound):
    """Split the content denominator among the factors without changing a term."""
    result=[]
    for term in terms:
        contents,vecs=zip(*(primitive(row) for row in term))
        c=prod(contents)
        if c.numerator!=1:
            raise ValueError('Unexpected primitive numerator')
        denom=c.denominator
        weights=[max(map(abs,v)) for v in vecs]
        def score(t):
            peaks=[F(a,b) for a,b in zip(weights,t)]
            return max(peaks),sum(peaks),t
        ds=min(options(denom,bound),key=score)
        scaled=tuple([F(x,d) for x in v] for v,d in zip(vecs,ds))
        if prod(F(1,d)/f for d,f in zip(ds,contents))!=1:
            raise ValueError('Rescaling mismatch')
        result.append(scaled)
    return result


def matrix(row,n):
    return [row[i:i+n] for i in range(0,len(row),n)]


def transpose(mat):
    return list(zip(*mat))


def inverse(mat):
    n=len(mat)
    if any(len(row)!=n for row in mat):
        raise ValueError('Non-square change of basis')
    a=[list(map(F,row))+[F(i==j) for j in range(n)] for i,row in enumerate(mat)]
    for j in range(n):
        k=next(i for i in range(j,n) if a[i][j])
        a[j],a[k]=a[k],a[j]
        a[j]=[x/a[j][j] for x in a[j]]
        for i in range(n):
            if i!=j and a[i][j]:
                a[i]=[x-a[i][j]*y for x,y in zip(a[i],a[j])]
    return [r[n:] for r in a]


def multiply(a,b):
    return [[sum(x*y for x,y in zip(row,col,strict=True) if x and y)
             for col in zip(*b)] for row in a]


def change_basis(terms,basis):
    x,y,g=[basis[k] for k in ('X','Y','G')]
    xi,yi,gi=map(inverse,(x,y,g))
    maps=((x,yi),(y,g),(transpose(xi),transpose(gi)))
    for t in terms:
        yield tuple([z for row in multiply(multiply(left,matrix(v,len(right))),right) for z in row]
                    for v,(left,right) in zip(t,maps,strict=True))


def stack(left,n1,right,n2):
    def pad(row,before,n,after):
        return [v for i in range(4) for v in [0]*before+row[i*n:i*n+n]+[0]*after]
    return [(u,pad(v,b,n,a),pad(w,b,n,a))
            for group,b,n,a in ((left,0,n1,n2),(right,n1,n2,0))
            for u,v,w in group]


def strassen(terms):
    # Signed, one-based block positions of U, V, W in row-major order.
    outer=[((1,4),(1,4),(1,4)),((3,4),(1,),(3,-4)),((1,),(2,-4),(2,4)),
           ((4,),(3,-1),(1,3)),((1,2),(4,),(-1,2)),((3,-1),(1,2),(4,)),
           ((2,-4),(3,4),(1,))]
    def expand(v,outer_row,n):
        out=[0]*(8*2*n)
        for pos in outer_row:
            row,col=divmod(abs(pos)-1,2)
            for i in range(4):
                first=(row*4+i)*2*n+col*n
                chunk=v[i*n:(i+1)*n]
                out[first:first+n]=chunk if pos>0 else [-x for x in chunk]
        return out
    return [tuple(expand(v,s,n) for v,s,n in zip(term,o,(4,16,16))) for o in outer for term in terms]


def series():
    raw=source('scheme_4x4x16_rank184.txt',16,184)
    basis=json.loads((HERE/'basis.json').read_text())
    a=balance(change_basis(raw,basis),132)
    b=balance(source('4x4x9_104.txt',9,104),120)
    c=source('4x4x10_115.txt',10,115)
    yield (4,4,16),a,'100 node, 60 block and 24 mixed products, basis change and rescaling'
    yield (4,4,25),stack(a,16,b,9),'Column split 16+9, 184+104'
    yield (4,4,26),stack(a,16,c,10),'Column split 16+10, 184+115'
    yield (4,4,32),stack(a,16,a,16),'Column split 16+16, 184+184'
    yield (8,8,32),strassen(a),'Strassen tensor product, 7 times 184'


def check_or_write(path, data, out):
    if out is None:
        if read(ROOT / (path + '.gz')) != data:
            raise ValueError(f'Generated coefficients differ in {path}')
    else:
        dst = out / path
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_bytes(data)


def scalar(x):
    return x.numerator if x.denominator == 1 else str(x)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, help='write the 15 uncompressed files instead of comparing')
    args = parser.parse_args()
    for fmt, terms, construction in series():
        m, k, n = fmt
        r = len(terms)
        name = 'x'.join(map(str, fmt))
        path = f'schemes/{name}_m{r}_Q.json'
        obj = dict(n=fmt, m=r, u=[], v=[], w=[])
        for u, v, w in terms:
            obj['u'].append(list(map(scalar, u)))
            obj['v'].append(list(map(scalar, v)))
            obj['w'].append([scalar(w[i*n+j]) for j in range(n) for i in range(m)])
        raw = (json.dumps(obj, separators=(',', ':')) + '\n').encode()
        check_or_write(path, raw, args.out)
        for f, body in export(raw):
            check_or_write(f, body, args.out)
        print(f'{name} ({r}) {construction}')


if __name__ == '__main__':
    main()

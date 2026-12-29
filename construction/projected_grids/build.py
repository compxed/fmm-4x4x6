"""Reproduce the exact schemes. Compare by default or write a fresh copy with --out."""
import argparse
from fractions import Fraction as F
from functools import lru_cache
import sys
from itertools import product
import json
from math import gcd,lcm,prod
from pathlib import Path
from geometry import (ROOT,read,oriented,matrix,flat,transpose,require,cube,grid,
                      tetra,cut26,cut15,cut34,restrict)
sys.path.insert(0,str(ROOT.parent))
from encode_blocks import export, read as unpack


@lru_cache(maxsize=65536)
def scaled(num,den):
    return num if den==1 else F(num,den) if num else 0


def balanced(terms):
    """Redistribute common denominators across the three factors of each term."""
    out = []
    for term in terms:
        vecs, contents = [],[]
        for row in term:
            d = lcm(*(x.denominator for x in row))
            a = [x.numerator*(d//x.denominator) for x in row]
            c = gcd(*a)
            require(c,'zero factor')
            vecs.append([x//c for x in a])
            contents.append(F(c,d))
        content = prod(contents)
        m = content.denominator
        weights = [max(map(abs,a)) for a in vecs]
        k = weights.index(min(weights))
        vecs[k] = [x*content.numerator for x in vecs[k]]
        weights[k] *= content.numerator
        ds = [1,1,1]
        prime = 2
        while m>1:
            if prime*prime>m:
                prime = m
            exponent = 0
            while m%prime==0:
                m //= prime
                exponent += 1
            room = [(exponent+2)//3]*3
            for _ in range(exponent):
                h = max((i for i in range(3) if room[i]),key=lambda j:F(weights[j],ds[j]))
                ds[h] *= prime
                room[h] -= 1
            prime += 1
        require(prod(ds)==content.denominator,'scaling mismatch')
        out.append(tuple([scaled(x,d) for x in a] for a,d in zip(vecs,ds)))
    return out


def cols(k,*terms):
    """Concatenate along the last axis. All inputs have the same m,k."""
    lengths = [len(t[0][1])//k for t in terms]
    total = sum(lengths)
    out = []
    left = 0
    for t,n in zip(terms,lengths):
        def pad(v):
            return flat([0]*left+list(row)+[0]*(total-n-left) for row in matrix(v,n))
        out.extend((u,pad(v),pad(w)) for u,v,w in t)
        left += n
    return out


def inner(m,*terms):
    """Concatenate along the contracted index."""
    lengths = [len(t[0][0])//m for t in terms]
    n = len(terms[0][0][2])//m
    out = []
    left = 0
    for t,k in zip(terms,lengths):
        right = sum(lengths)-k-left
        for u,v,w in t:
            out.append((flat([0]*left+list(row)+[0]*right for row in matrix(u,k)),
                        [0]*(n*left)+list(v)+[0]*(n*right),w))
        left += k
    return out


def swap_kn(terms,m):
    return [(w,flat(transpose(matrix(v,len(w)//m))),u) for u,v,w in terms]


def unitcol(m,k):
    def one(size,i):
        return [int(j==i) for j in range(size)]
    return [(one(m*k,i*k+j),one(k,j),one(m,i)) for i,j in product(range(m),range(k))]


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
    a = balanced(grid(4))
    b = balanced(cut15(a))
    yield (4,4,16),a,'100 + 60 + (26 - 8) + 4'
    yield (4,4,15),b,'Restriction of 182 by one column, seven zero products'
    for d,extra in [(1,unitcol(4,4)),(5,read('4x4x5_61.txt')),(6,read('4x4x6_72.txt')),
                    (8,read('4x4x8_95.txt')),(9,balanced(read('4x4x9_104.txt'))),
                    (10,read('4x4x10_115.txt')),(11,read('4x4x11_129.txt')),(15,b),(16,a)]:
        yield (4,4,16+d),cols(4,a,extra),f'182 + {len(extra)}'
    yield (8,8,32),strassen(a),'Strassen tensor product, 7 times 182'
    a = balanced(grid(5))
    yield (4,5,25),a,'180 + 120 + 40 + 10'
    yield (4,5,24),restrict(a,25,[24]),'Restriction of 350 by one column, eight zero products'
    for d,path in enumerate([None,'2x4x5_32.txt','3x4x5_47.txt','4x4x5_61.txt',
                             '4x5x5_76.txt','4x5x6_90.txt','4x5x7_104.txt'],1):
        extra = list(oriented(path,(4,5,d))) if path else unitcol(4,5)
        yield (4,5,25+d),cols(5,a,extra),f'350 + {len(extra)}'
    a = balanced(grid(6))
    yield (4,6,36),a,'294 + 210 + 68 + 20'
    yield (4,6,35),restrict(a,36,[35]),'Restriction of 592 by one column, nine zero products'
    alt = grid(6,True)
    yield (4,6,34),balanced(cut34(alt)),'Alternate lift, two columns removed, 592 - 18 - 1'
    yield (4,6,33),balanced(restrict(alt,36,[7,11,31])),'Alternate lift, three columns removed, 592 - 30'
    a = balanced(tetra())
    main = {26:cut26(a),27:a}
    yield (3,8,27),a,'192 + 144 + 2 times 63'
    yield (3,8,26),main[26],'Restriction of 462 by one column, ten zero products'
    s338 = cols(3,read('3x3x6_40.txt'),list(oriented('2x3x3_15_interp.txt',(3,3,2))))
    s328 = cols(2,*([list(oriented('2x3x4_20.txt',(3,2,4)))]*2))
    for j,t in enumerate([unitcol(3,8),swap_kn(s328,3),swap_kn(s338,3),
                          swap_kn(read('3x4x8_73.txt'),3),swap_kn(read('3x5x8_90.txt'),3)],28):
        main[j] = cols(8,a,t)
        yield (3,8,j),main[j],f'462 + {len(t)}'
    b = cols(4,*([read('3x4x9_80.txt')]*3))
    c = inner(3,a,b)
    yield (3,12,27),c,'462 + 3 times 80'
    yield (3,12,30),cols(12,c,swap_kn(cols(3,*([read('3x3x6_40.txt')]*2)),3)),'702 + 2 times 40'
    yield (3,12,31),cols(12,c,swap_kn(cols(4,*([read('3x4x6_54.txt')]*2)),3)),'702 + 2 times 54'
    yield (3,16,27),inner(3,a,a),'462 + 462'
    old = read('3x11x24_552.txt')
    s3611 = cols(6,swap_kn(read('3x3x6_40.txt'),3),*([swap_kn(read('3x4x6_54.txt'),3)]*2))
    for j,t in enumerate([list(oriented('2x3x11_55.txt',(3,2,11))),read('3x3x11_76.txt'),None,
                          cols(5,read('3x5x5_58.txt'),read('3x5x6_68.txt')),s3611],26):
        other = cols(11,old,swap_kn(t,3)) if t else read('3x11x28_652.txt')
        g = inner(3,main[j],other)
        yield (3,19,j),g,f'{len(main[j])} + {len(other)}'
        if j==27:
            yield (3,23,27),inner(3,b,g),'240 + 1090'
    yield (3,23,32),inner(3,main[32],read('3x15x32_992.txt')),'552 + 992'
    yield (2,8,8),cube(),'Example only. 54 + 27 + (20 - 4)'


def scalar(x):
    return x.numerator if x.denominator==1 else str(x)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,help='write generated files under this directory')
    args = parser.parse_args()
    def save(path,data):
        if not args.out:
            dst = (ROOT/'research'/Path(path).name if fmt==(2,8,8)
                   else ROOT.parents[1]/(path+'.gz'))
            require(unpack(dst)==data, f'byte mismatch: {path}')
        else:
            p = args.out/path
            p.parent.mkdir(parents=True,exist_ok=True)
            p.write_bytes(data)
    for fmt,terms,construction in series():
        m,k,n = fmt
        r = len(terms)
        name = 'x'.join(map(str,fmt))
        path = f'schemes/{name}_m{r}_Q.json'
        obj = dict(n=fmt,m=r,u=[],v=[],w=[])
        den = 1
        for u,v,w in terms:
            den = lcm(den,*(x.denominator for group in (u,v,w) for x in group))
            obj['u'].append(list(map(scalar,u)))
            obj['v'].append(list(map(scalar,v)))
            obj['w'].append([scalar(w[i*n+j]) for j in range(n) for i in range(m)])
        raw = (json.dumps(obj,separators=(',',':'))+'\n').encode()
        save(path,raw)
        for f,body in export(raw):
            save(f,body)
        print(name,r,den,prod(fmt)**2,construction,flush=True)


if __name__=='__main__':
    main()

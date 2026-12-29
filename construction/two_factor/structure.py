"""Check the denominator witnesses and pair ranks without using the generator."""
from fractions import Fraction as F
import gzip
from itertools import combinations
import json
from math import gcd,lcm,prod
from pathlib import Path
from random import Random

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
P = 1009


def need(ok,message):
    if not ok:
        raise ValueError(message)


def read(path,n,r):
    terms=[]
    data = (ROOT / path).read_bytes()
    if path.endswith('.gz'):
        data = gzip.decompress(data)
    for line in data.decode('ascii').splitlines():
        if line.startswith('#'):
            continue
        row=list(map(F,line.replace('|',' ').split()))
        need(len(row)==16+8*n,path)
        terms.append((row[:16],row[16:16+4*n],row[16+4*n:]))
    need(len(terms)==r,path)
    return terms


def trace(u,v,w):
    return sum(u[4*i+j]*v[16*j+s]*w[16*i+s]
               for i in range(4) for j in range(4) for s in range(16))


def matrix(v,width):
    return [v[i:i+width] for i in range(0,len(v),width)]


def mul(a,b):
    rows=[]
    for row in a:
        z=[F(0)]*len(b[0])
        for x,m in zip(row,b,strict=True):
            if x:
                for j,y in enumerate(m):
                    if y:
                        z[j]+=x*y
        rows.append(z)
    return rows


def ratio(a,b):
    pairs=[(x,y) for row,col in zip(a,b,strict=True) for x,y in zip(row,col,strict=True)]
    scale=next(F(x,y) for x,y in pairs if y)
    need(scale and all(x==scale*y for x,y in pairs),'Non-proportional factors')
    return scale


def nonsingular(a):
    rows=[list(r) for r in a]
    n=len(a)
    for i in range(n):
        k = next((j for j in range(i, n) if rows[j][i] % P), None)
        need(k is not None, 'Singular basis modulo 1009')
        rows[i],rows[k]=rows[k],rows[i]
        for j in range(i+1,n):
            c=rows[j][i]*pow(rows[i][i],-1,P)%P
            rows[j]=[(x-c*y)%P for x,y in zip(rows[j],rows[i],strict=True)]


def content(v):
    d=lcm(*(x.denominator for x in v))
    return F(gcd(*(int(x*d) for x in v)),d)


def check_scaling(orig,balanced):
    bases=json.loads((HERE/'basis.json').read_text())
    x,y,g=[bases[k] for k in 'XYG']
    for mat, size in zip((x, y, g), (4, 4, 16)):
        need(len(mat) == size and all(len(row) == size for row in mat), 'Bad basis dimensions')
        need(all(type(v) is int for row in mat for v in row), 'Expected an integer matrix')
        nonsingular(mat)
    xt,gt=[list(zip(*a)) for a in (x,g)]
    for old,new in zip(orig,balanced,strict=True):
        u,v,w=[matrix(vec,n) for vec,n in zip(old,(4,16,16))]
        a,b,c=[matrix(vec,n) for vec,n in zip(new,(4,16,16))]
        scales=[ratio(mul(a,y),mul(x,u)),ratio(b,mul(y,mul(v,g))),
                ratio(mul(xt,mul(c,gt)),w)]
        need(prod(scales)==1,'Product rescaling mismatch')
    for terms,d in [(orig,76032),(balanced,19008)]:
        common=lcm(*(prod(content(v) for v in term).denominator for term in terms))
        need(common==d,('Primitive common denominator',common))
    print('All 184 terms agree after the stated basis change and rescaling.')
    for terms,d,nnz in [(orig,266112,14667),(balanced,132,7933)]:
        need(lcm(*(x.denominator for t in terms for v in t for x in v))==d,'Wrong denominator')
        need(sum(bool(x) for t in terms for v in t for x in v)==nnz,'Wrong support count')
        print('Coefficient LCD',d,'nonzeros',nnz)
        for i,j,witness in [(1,29,F(65,384)),(162,4,F(793,1056))]:
            a,b=terms[i-1],terms[j-1]
            val=trace(a[0],b[1],b[2])*trace(b[0],a[1],a[2])
            need(val==witness,(i,j,val))
            print('I',i,j,val)
    # Any equivalent scheme of LCD D has D**6 divisible by both denominators.
    need(384==2**7*3 and 1056==2**5*3*11,'Factorization')
    need(2**((7+5)//6)*3*11==132,'Lower bound')
    print('Minimum LCD in the standard change-of-basis and rescaling orbit: 132')


def rank_certificate(x,y):
    # Each column below is an actual coordinate of the flattened pair.
    # Stop at full rank. Column shuffling affects speed only.
    indices=[(i,j) for i in range(len(x[0])) for j in range(len(y[0]))]
    Random(0).shuffle(indices)
    pivots={}
    for i,j in indices:
        col=[a[i]*b[j]%P for a,b in zip(x,y)]
        for t in range(len(col)):
            if not col[t]:
                continue
            if t not in pivots:
                inv=pow(col[t],-1,P)
                pivots[t]=[u*inv%P for u in col[t:]]
                break
            c=col[t]
            col[t:]=[(u-c*v)%P for u,v in zip(col[t:],pivots[t])]
        if len(pivots)==len(x):
            break
    return len(pivots)


def pair_ranks(terms):
    def mod(row):
        return [v.numerator*pow(v.denominator,-1,P)%P for v in row]
    matrices=[[mod(t[k]) for t in terms] for k in range(3)]
    result=[rank_certificate(x,y) for x,y in combinations(matrices,2)]
    print('Pair ranks UV, UW, VW over F_1009:',result,flush=True)
    need(result==[len(terms)]*3,'Rank certificate failed')


def main():
    a=read('construction/seeds/scheme_4x4x16_rank184.txt',16,184)
    b=read('schemes/4x4x16_184.txt.gz',16,184)
    check_scaling(a,b)
    pair_ranks(b)
    pair_ranks(read('construction/seeds/4x4x9_104.txt',9,104))
    pair_ranks(read('construction/seeds/4x4x10_115.txt',10,115))
    strassen=[
        ([1,0,0,1],[1,0,0,1],[1,0,0,1]),
        ([0,0,1,1],[1,0,0,0],[0,0,1,-1]),
        ([1,0,0,0],[0,1,0,-1],[0,1,0,1]),
        ([0,0,0,1],[-1,0,1,0],[1,0,1,0]),
        ([1,1,0,0],[0,0,0,1],[-1,1,0,0]),
        ([-1,0,1,0],[1,1,0,0],[0,0,0,1]),
        ([0,1,0,-1],[0,0,1,1],[1,0,0,0])]
    pair_ranks(strassen)


if __name__=='__main__':
    main()

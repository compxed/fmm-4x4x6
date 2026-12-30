"""Exact polynomial proof for the 3 x 4 x 9 family. Python 3.10+, standard library.
Run python3 verify_family.py [--t 1/4 --out example.json] for a dense MMC file.
--t inf gives the limit at infinity. Indices in family.json are row-major.
"""
import argparse, json
from pathlib import Path
from fractions import Fraction as Q
from itertools import product
from functools import reduce

def check(ok, *info):
    if not ok:
        raise ValueError(info)

def trim(p):
    while len(p)>1 and p[-1]==0:
        p.pop()
    return p

def mul(a,b):
    v=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            v[i+j]+=x*y
    return trim(v)

def addto(a,b,c=1):
    a.extend([0]*max(0,len(b)-len(a)))
    for i,x in enumerate(b):
        a[i]+=c*x
    return trim(a)

def divide(a,b):
    a=a[:]
    q=[0]*(len(a)-len(b)+1)
    check(b[-1] and q)
    for j in reversed(range(len(q))):
        q[j],r=divmod(a[j+len(b)-1] if len(a)>=j+len(b) else 0,b[-1])
        check(r==0)
        addto(a,[0]*j+b,-q[j])
    check(a==[0])
    return q

def prove(x):
    check(x['n']==[3,4,9] and x['m']==80)
    check(all(len(x[h])==80 for h in 'uvwd'))
    D=x['D']
    check(D==reduce(mul,[[9072],[-7,1],[-1,1],[5,7]]))
    errors=[[0] for _ in range(12*36*27)]
    for h in range(80):
        d=x['d'][h]
        factor=divide(D,d)
        sets=[]
        for letter,width in zip('uvw',(12,36,27)):
            row=x[letter][h]
            check(len(row)==width and all(p and all(type(z)==int for z in p) for p in row))
            sets.append([(i,p) for i,p in enumerate(row) if p!=[0]])
        check(all(sets))
        check(sum(max(len(p)-1 for _,p in row) for row in sets)==len(d)-1)
        for i,u in sets[0]:
            f=mul(factor,u)
            for j,v in sets[1]:
                g=mul(f,v)
                for k,w in sets[2]:
                    addto(errors[(36*i+j)*27+k],mul(g,w))
    for i,j,k in product(range(12),range(36),range(27)):
        val=errors[(36*i+j)*27+k]
        target=(i%4==j//9 and i//4==k//9 and j%9==k%9)
        check(val==(D if target else [0]),i,j,k,val)
    print('OK: 11664 identities in Z[t], D = 9072*(t-7)*(t-1)*(7*t+5)')

def specialize(x,s):
    t=None if s=='inf' else Q(s)
    def ev(p,degree):
        if t is None:
            return Q(p[-1] if len(p)==degree+1 else 0)
        return sum(a*t**j for j,a in enumerate(p))
    def encode(v):
        return int(v) if v.denominator==1 else str(v)
    y=dict(n=x['n'],m=80)
    for letter in 'uvw':
        rows=[]
        for h,row in enumerate(x[letter]):
            d=x['d'][h]
            denom=ev(d,len(d)-1)
            check(denom,'excluded parameter',s)
            g=max(len(p)-1 for p in row)
            vals=[encode(ev(p,g)/(denom if letter=='w' else 1)) for p in row]
            check(any(vals),'vanishing term',h,letter)
            if letter=='w':
                vals=[vals[i*9+j] for j in range(9) for i in range(3)]
            rows.append(vals)
        y[letter]=rows
    return y

if __name__=='__main__':
    args=argparse.ArgumentParser(description=__doc__)
    args.add_argument('--t',help='rational number or inf')
    args.add_argument('--out',type=Path,help='new MMC JSON file')
    options=args.parse_args()
    x=json.loads(Path(__file__).with_name('family.json').read_text())
    prove(x)
    if options.t is not None:
        y=specialize(x,options.t)
        print('Valid specialization at',options.t)
        if options.out:
            with options.out.open('x') as out:
                json.dump(y,out,separators=(',',':'))
                out.write('\n')
    elif options.out:
        args.error('--out requires --t')

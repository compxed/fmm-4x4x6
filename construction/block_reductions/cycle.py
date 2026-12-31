"""Generate the four-edge cycle and its double. Python standard library only."""
import argparse
from fractions import Fraction as Q
from itertools import product
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
# Four columns per frame. The first pair diagonalizes one signed permutation,
# the other pair diagonalizes the commuting neighbour. Inverse = transpose/2.
ROWS = [
    ["++..", "..++", "+-..", "..+-"],
    ["+.+.", "+.-.", ".+.+", ".+.-"],
    ["++..", "+-..", "..++", "..+-"],
    ["+.+.", ".+.+", "+.-.", ".+.-"],
]
FRAMES = [list(zip(*[[{"+":1, "-":-1, ".":0}[x] for x in row] for row in a])) for a in ROWS]


def add(a, b, weight=1):
    return [x+weight*y for x,y in zip(a,b,strict=True)]


def scale(a, k):
    return [x*k for x in a]


def pauli(e, a):
    """XI, ZI, IX, IZ in order."""
    bit = (2,2,1,1)[e % 4]
    if e % 2:
        return [-x if i & bit else x for i,x in enumerate(a)]
    return [a[i ^ bit] for i in range(4)]


def cycle(t=2, n=4):
    """Yield U,V,W. V and W are stored in column order inside this function."""
    t = Q(t)
    if not t or n not in (4,8):
        raise ValueError("use t != 0 and n = 4 or 8")
    edges = [(e-e%2, (e-1+e%2)%n, t if e == 0 else Q(1)) for e in range(n)]

    def lift(node, vector, left):
        # Apply the output shear S to a column, or the input shear R to a row.
        r = [0]*(4*n)
        r[4*node:4*node+4] = vector
        for e,(s,d,h) in enumerate(edges):
            if node == (s if left else d):
                k = 4*(d if left else s)
                r[k:k+4] = add(r[k:k+4], pauli(e if left else e-1, vector), -h)
        return r

    for e,(s,d,h) in enumerate(edges):
        E, G = FRAMES[e % 4], FRAMES[(e-1) % 4]
        for (i,x),(j,y) in product([(0,1),(2,-1)], repeat=2):
            a = [Q(l*r,2) for l in E[i] for r in G[j]]
            b = [Q(l*r,2) for l in E[i+1] for r in G[j+1]]
            u, v = [lift(s,scale(z,Q(1,2)),False) for z in G[j:j+2]]
            r = lift(d,scale(add(G[j],G[j+1],-x),Q(1,2)),False)
            out = lift(s,scale(add(E[i],E[i+1],-y),1/(2*h)),True)
            yield a, add(r,u,2*h), add(lift(d,E[i],True),out)
            yield b, add(scale(r,-x),v,-2*h), add(lift(d,E[i+1],True),out,y)
            yield add(a,b,-x*y), r, scale(out,-1)


def rotate(row, matrix, axis, shape):
    a,b = shape
    return [sum(Q(matrix[(i,j)[axis]][l]) * row[l*b+j if axis == 0 else i*b+l]
                for l in range(shape[axis])) for i in range(a) for j in range(b)]


def simplify(terms, version):
    """Change three bases and balance within each product."""
    data = json.loads((HERE / (version + ".json")).read_text())
    # U,V,W have all been converted to row order here.
    inc = (((2,0),(0,0)), ((0,1),(1,0)), ((1,1),(2,1)))
    for k,A,B in data['maps']:
        if not all(sum(Q(x)*Q(y) for x,y in zip(a,b)) == (i==j)
                   for i,a in enumerate(A) for j,b in enumerate(B)):
            raise ValueError("bases must be dual")
        for tri in terms:
            for (p,j),matrix in zip(inc[k],(A,B)):
                tri[p] = rotate(tri[p],matrix,j,(4,4))
    for tri,(a,b,c) in zip(terms,data['scales'],strict=True):
        if Q(a)*Q(b)*Q(c) != 1:
            raise ValueError("invalid product scaling")
        for h,x in enumerate((a,b,c)):
            tri[h] = scale(tri[h],Q(x))


def scalar(x):
    return int(x) if Q(x).denominator == 1 else str(x)


def scheme(t=2, n=4, version="raw"):
    def to_rows(x):
        return [x[4*j+i] for i in range(4) for j in range(n)]
    terms = [[u,to_rows(v),to_rows(w)] for u,v,w in cycle(t,n)]
    if version != 'raw':
        if n != 4 or Q(t) != 2 or version not in ('sparse','half'):
            raise ValueError("the two balanced files are for t=2 and n=4")
        simplify(terms,version)
    # MMC layout. U and V in row order. W is in column order.
    return dict(n=[4,4,n], m=len(terms),
                u=[[scalar(x) for x in u] for u,v,w in terms],
                v=[[scalar(x) for x in v] for u,v,w in terms],
                w=[[scalar(w[i*n+j]) for j in range(n) for i in range(4)] for u,v,w in terms])


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--t",type=Q,default=Q(2))
    parser.add_argument("--n",type=int,default=4,choices=(4,8))
    parser.add_argument("--version",choices=("raw","sparse","half"),default="raw")
    parser.add_argument("out",type=Path)
    args = parser.parse_args()
    args.out.write_text(json.dumps(scheme(args.t,args.n,args.version),separators=(',',':'))+'\n')

"""Construct the symmetric lift for 4x7x49 and restrict it to 45 through 48 columns."""
import sys, math, importlib.util
from pathlib import Path
from itertools import product, permutations
src=Path(__file__).resolve().parents[3]
grids=src/'construction/projected_grids'
sys.path[:0]=[str(src/'construction'),str(grids),str(src)]
import node_grid as ng,geometry as geo
spec = importlib.util.spec_from_file_location('balancer',grids/'build.py')
balancer=importlib.util.module_from_spec(spec)
spec.loader.exec_module(balancer)


class Seven(ng.Grid):
    def __init__(self):
        n = self.n = 7
        self.labels = range(n+1)
        self.z = (0,1,-1,2,-2,3,-3,4)
        self.p = [ng.lagrange(x, self.z[3:5]) for x in self.z]
        self.q = [ng.lagrange(x, self.z[:n]) for x in self.z]
        self.probes = [i for i in range(n) if i!=3]
        self.theta = [self.sample(lambda s,t:(t-s)*t**e) for e in range(n-1)]
        self.inv = ng.inverse([[v[i] for v in self.theta] for i in self.probes])


def inherited():
    grid = Seven()
    nodes = list(grid.nodes())
    print('nodes',len(nodes),flush=True)
    lines = list(grid.correct(nodes,list(grid.blocks())))
    print('lines',len(lines),flush=True)
    mixed = list(grid.mixed(nodes+lines))
    print('residual before projection',len(mixed),flush=True)
    assert len(mixed)==182
    return geo.standardized((u,w) for u,_,w in nodes+lines+mixed[-35:])


def projection():
    # Factor K_7 into near-perfect matchings, using a permutation to reduce the determinants.
    def det(x,y,z):
        (a,b,_),(c,d,_),(u,v,_)=x,y,z
        return (a-u)*(d-v)-(b-v)*(c-u)
    z=Seven().z
    def trial(p):
        groups=[[(p[(k+i)%7],p[(k-i)%7]) for i in range(1,4)] for k in range(7)]
        vals=[abs(det(*((z[i]*z[j],z[i]+z[j],1) for i,j in g))) for g in groups]
        if all(vals):
            q=math.lcm(*vals)
            a=q
            for b in (2,3,5,7):
                while a%b==0:a//=b
            return ((a,q,sum(vals)),groups,vals)
    best,groups,vals=min(r for p in permutations(range(7)) if (r:=trial(p)))
    print('edge partition',groups,'determinants',vals,flush=True)
    S=[[1,0,0,0],[0,1,1,0],[0,0,0,1]]
    T=[[int((i,j) in g or (j,i) in g) for i,j in product(range(7),repeat=2)] for g in groups]
    return S,T


def aux(S,T):
    fname='3x7x7_111.txt'
    path=src/'construction/seeds'/fname
    geo.SEEDS[fname]=(path,'c5ef3cdbb7042e6da608445dc7408e57d959deba2cf466034d452e7b382bbd60')
    return geo.standardized((geo.flat(geo.mul(geo.matrix(u,3),S)),geo.flat(geo.mul(geo.matrix(w,7),T))) for u,v,w in geo.oriented(fname,(7,3,7)))

from rules import restrict,reduce_pairs


def lifted(n,groups):
    S=[[1,0,0,0],[0,1,1,0],[0,0,0,1]]
    T=[[int((i,j) in g or (j,i) in g) for i,j in product(range(n),repeat=2)] for g in groups]
    return S,T


def base_terms(n,pairs):
    raw=geo.recover(n,4,n*n,pairs)
    return balancer.balanced([(geo.flat(geo.transpose(geo.matrix(u,4))),w,v) for u,v,w in raw])


def series():
    common=inherited()
    first=base_terms(7,common+aux(*projection()))
    yield 7,49,930,first
    yield 7,48,920,restrict(first,49,[0])
    alt=lifted(7,[[(1,1),(1,3),(3,3)],[(1,2),(2,3),(4,4)],[(1,4),(2,2),(3,4)],
                   [(1,5),(3,5),(3,6)],[(1,6),(2,4),(2,6)],[(2,5),(4,5),(4,6)],[(5,5),(5,6),(6,6)]])
    second=base_terms(7,common+aux(*alt))
    for cut,count in [([0,1],909),([0,1,7],897),([0,1,2,7],885)]:
        n=49-len(cut)
        terms=restrict(second,49,cut)
        print('after restriction',n,len(terms),flush=True)
        if n in (47,45):
            terms=balancer.balanced(reduce_pairs(terms,geo,n))
        yield 7,n,count,terms

"""Reconstruct the geometric witnesses. Python 3.10+ and the pinned repository."""
import hashlib
import gzip
import json
import random
from functools import lru_cache

from pathlib import Path
import sys,math,importlib.util
from fractions import Fraction as F
import itertools as it
root=Path(__file__).resolve().parents[3]
grids=root/'construction/projected_grids'
sys.path[:0]=[str(root/'construction'),str(grids),str(root)]
import geometry as g, grid_349 as gr
spec=importlib.util.spec_from_file_location('encode_grid',grids/'build.py')
enc=importlib.util.module_from_spec(spec)
spec.loader.exec_module(enc)


from structure import source_pairs, eye
from node_grid import reduce_rows
# Bareiss determinant from the pinned construction/projected_grids/latin.py.

def determinant(mat):
    a = [r[:] for r in mat]
    d,sign = 1,1
    for j in range(len(a)-1):
        pivot = next((i for i in range(j,len(a)) if a[i][j]),None)
        if pivot is None:
            return 0
        if pivot != j:
            sign *= -1
            a[j],a[pivot] = a[pivot],a[j]
        for i in range(j+1,len(a)):
            for k in range(j+1,len(a)):
                num = a[i][k]*a[j][j]-a[i][j]*a[j][k]
                a[i][k],rem = divmod(num,d)
                g.require(not rem,'Bareiss division')
        d = a[j][j]
    return sign*a[-1][-1]

HERE = Path(__file__).resolve().parent


def read_json(name):
    return json.loads((HERE / name).read_bytes())


def restrict_pairs(pairs,n,cut):
    keep=[j for j in range(n) if j not in cut]
    return g.standardized((u,[row[j] for row in g.matrix(w,n) for j in keep]) for u,w in pairs if any(row[j] for row in g.matrix(w,n) for j in keep))


def grid8():
    t=restrict_pairs(list(gr.nodes())+list(gr.blocks()),9,[4])
    return g.recover(3,4,8,t)


@lru_cache(None)
def original(n):
    """Pairs on the two-axis grid before any correction for the missing slices."""
    if n in (5,6):return g.standardized((u,w) for u,_,w in g.grid_input(n)[:2*n*n*(n+1)])
    from node_grid import Grid,inverse,lagrange
    class Larger(Grid):
        def __init__(self,n):
            self.n=n
            self.labels=range(n+1)
            self.z=(0,1,-1,2,-2,3,-3,4,-4,5,-5)[:n+1]
            self.p=[lagrange(x,self.z[3:5]) for x in self.z]
            self.q=[lagrange(x,self.z[:n]) for x in self.z]
    h=Larger(n)
    return g.standardized([(u,w) for u,_,w in h.nodes()]+[(u,w) for u,_,_,w,_ in h.blocks()])


def det(M):
    r=len(M)
    if r==1:return M[0][0]
    return sum((-1)**i*x*det([row[:i]+row[i+1:] for row in M[1:]]) for i,x in enumerate(M[0]) if x)


def span(n,S,points):
    z=[0,1,-1,2,-2,3,-3,4,-4,5,-5]
    def p(i):return [z[i],-1] if n==4 else [z[i]-2,z[i]+2]
    return abs(det([[sum(x*y for x,y in zip(s,g.kron(p(i),p(j)))) for s in S] for i,j in points]))
I=[[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]]


def choose(n,d,S,b,dead=(),seed=103):
    # d directions are dropped, and the remaining groups are completed using S.
    dead=list(dead)
    if 4*(d-len(dead))+len(dead)+b*len(S)!=(n-1)**2:
        raise ValueError("unbalanced partition")
    pts=set(it.product(range(n-1),repeat=2))-set(dead)
    rng=random.Random(seed)
    probes=[I]*(d-len(dead))+[S]*b
    for _ in range(500):
        remaining=sorted(pts)
        rng.shuffle(remaining)
        parts=[]
        for rows in probes:
            k=len(rows)
            take=next((x for x in it.combinations(remaining,k) if span(n,rows,x)),None)
            if not take:break
            parts.append(take)
            remaining=[x for x in remaining if x not in take]
        if not remaining:
            return [(t,) for t in dead]+parts
    raise ValueError('partition')


def project(pairs,n,cut):
    # Each vector in cut has its own support. Quotient by their span.
    omit=[t[0] for t in cut]
    targets=[(t[0],j) for t in cut for j in t[1:]]
    keep=[j for j in range(n) if j not in omit]
    def proj(w):
        a=list(w)
        for i,j in targets:a[j]-=a[i]
        return [a[i] for i in keep]
    out=[]
    for u,w in pairs:
        W=g.flat(proj(x) for x in g.matrix(w,n))
        if any(W):out.append((u,W))
    return g.standardized(out)


def orient(data,source,perm):
    m,k,n=source
    dims=(m,k,n)
    for t in data:
        def pick(i,j):
            x,y=perm[i],perm[j];a,b=sorted((x,y))
            f=t[{(0,1):0,(1,2):1,(0,2):2}[a,b]]
            return f if x<y else g.flat(g.transpose(g.matrix(f,dims[b])))
        yield (pick(0,1),pick(1,2),pick(0,2))


def orient_to(data,source,target):
    pi=next(a for a in it.permutations(range(3)) if tuple(source[i] for i in a)==target)
    return list(orient(data,source,pi))


def star(n):
    # A (2 x 2) times (2 x n) by pairs of columns
    outer=[((1,4),(1,4),(1,4)),((3,4),(1,),(3,-4)),((1,),(2,-4),(2,4)),
           ((4,),(3,-1),(1,3)),((1,2),(4,),(-1,2)),((3,-1),(1,2),(4,)),
           ((2,-4),(3,4),(1,))]
    def row(f):return [int(j in f)-int(-j in f) for j in range(1,5)]
    t=[tuple(row(f) for f in line) for line in outer]
    return enc.cols(2,*([t]*(n//2)+([enc.unitcol(2,2)] if n%2 else [])))


def small(n,a,b):
    if a==1 or b==1:
        return orient_to(enc.unitcol(n,max(a,b)),(n,max(a,b),1),(n,a,b))
    if a==b==2:return orient_to(star(n),(2,2,n),(n,2,2))
    names={(5,2,4):'2x4x5_32.txt',(6,3,3):'3x3x6_40.txt',(7,2,4):'2x4x7_45.txt',
           (7,2,6):'2x6x7_65.txt',(7,2,8):'2x7x8_85.txt'}
    file=names[n,a,b]
    path=root/'construction/seeds'/file
    if file not in g.SEEDS:
        import hashlib
        g.SEEDS[file]=(path,hashlib.sha256(path.read_bytes()).hexdigest())
    return list(g.oriented(file,(n,a,b)))


def solve(n,d,S,b,dead=(),seed=103,groups=None,verbose=False):
    pairs=list(original(n))
    if groups is None:groups=choose(n,d,S,b,dead,seed)
    flat=[[i*n+j for i,j in r] for r in groups]
    if b:
        T=[[int(i in group) for i in range(n*n)] for group in flat[d:]]
        for u,v,w in small(n,len(S),b):
            pairs.append((g.flat(g.mul(g.matrix(u,len(S)),S)),g.flat(g.mul(g.matrix(w,b),T))))
    t=project(pairs,n*n,flat[:d])
    if verbose:print('pairs',n,d,len(t),groups,flush=True)
    terms=recover(n,4,n*n-d,t,True)
    if n>4:terms=[(g.flat(g.transpose(g.matrix(u,4))),w,v) for u,v,w in terms]
    return terms
S1=[[1,0,0,1]]
S2=[[1,0,0,1],[0,1,1,0]]
S3=[[1,0,0,0],[0,1,1,0],[0,0,0,1]]
cases=[(5,4,[],0),(5,3,S2,2),(5,2,S2,4),(6,7,[],0,[(0,0)]),(6,6,S1,1),(6,5,S1,5),(6,4,S3,3),
       (7,9,[],0),(7,8,S2,2),(7,7,S2,4),(7,6,S2,6),(7,5,S2,8)]


def recover(m,k,n,pairs,stats=False):
    """Select a basis of U-W pairs and solve for all B forms over Q."""
    coeff=[{} for _ in range(m*k*m*n)]
    for t,values in enumerate(source_pairs(pairs)):
        for j,y in values.items():coeff[j][t]=y
    pivot=g.eliminate(sorted(coeff,key=len))
    sub=[pairs[j] for j in sorted(pivot)]
    r=len(sub)
    width=m*n
    rows=[{} for _ in range(m*k*width)]
    for t,values in enumerate(source_pairs(sub)):
        for j,y in values.items():rows[j][t]=y
    for i,j,l in it.product(range(m),range(k),range(n)):
        rows[(i*k+j)*width+i*n+l][r+j*n+l]=1
    piv=g.eliminate(sorted(rows,key=len))
    if len(piv)!=r:
        raise ValueError("insufficient pivots")
    ans=[None]*r
    for i in reversed(range(r)):
        row=piv[i]
        val=[row.get(r+j,0) for j in range(k*n)]
        for h,x in row.items():
            if i<h<r:
                for j,y in enumerate(ans[h]):
                    if y:val[j]-=x*y
        ans[i]=[F(x,row[i]) if x else 0 for x in val]
    out=[(u,ans[i],w) for i,(u,w) in enumerate(sub) if any(ans[i])]
    if stats:print('input',m,k,n,'pairs',len(pairs),'independent',r,'used',len(out),flush=True)
    return out


def span_maps(T):
    A,piv=reduce_rows(T)
    keep=[j for j in range(len(T[0])) if j not in piv]
    return [[int(h==j)-sum((A[i][j] for i,q in enumerate(piv) if h==q),0) for j in keep] for h in range(len(T[0]))]


def build(T,fn=lambda i,j,k:i^j^k):
    pairs=g.tetra_base(fn)[0]
    A=span_maps(T)
    P=g.standardized((u,g.flat(g.mul(g.matrix(w,27),A))) for u,w in pairs)
    return recover(3,8,20,P,True)


def cut(t,X,Y,n):
    # X removed input directions in V row space and Y in W (annihilators dual).
    from node_grid import inverse
    def rref(X):
        from node_grid import reduce_rows
        return reduce_rows(X)
    A,piv=rref(X)
    M=g.mul(A,g.transpose(Y))
    Z=g.mul(g.transpose(inverse(M)),Y)
    keep=[j for j in range(n) if j not in piv]
    # v' = v_nonpiv - v_piv A_nonpiv, w' = w - (w A^T)Z
    def cols(v):return [row[k] for row in v for k in keep]
    out=[]
    for u,v,w in t:
        V,W=g.matrix(v,n),g.matrix(w,n)
        sl=lambda t,p,q:[a-b for a,b in zip(cols(t),cols(g.mul(p,q)))]
        a=sl(V,[[row[k] for k in piv] for row in V],A)
        b=sl(W,g.mul(W,g.transpose(A)),Z)
        if any(a) and any(b):out.append((u,a,b))
    return out


def compression(t,j,n):
    dct={}
    for i,term in enumerate(t):
        span={g.primitive(a) for a in g.matrix(term[j],n) if any(a)}
        if len(span)==1:dct.setdefault(span.pop(),[]).append(i)
    return dct


def dot(x,y):return sum(i*j for i,j in zip(x,y))


def compress(t,D):
    B=compression(t,1,20);C=compression(t,2,20)
    ranked=[]
    for X in it.combinations([a for a in B if len(B[a])>=8],D):
        opts=[b for b in C if len(C[b])>=6 and any(dot(a,b) for a in X)]
        for Y in it.combinations(opts,D):
            if not det([[dot(a,b) for b in Y] for a in X]):continue
            u=cut(t,X,Y,20)
            ranked.append((len(u),X,Y))
    if not ranked:return
    q,X,Y=min(ranked)
    u=cut(t,X,Y,20)
    print(q,[(B[x]) for x in X],[C[y] for y in Y],flush=True)
    return u


def lifts(T=None):
    if T is None:T=g.tetra_projection()
    return T


def reduced(pairs,T=None):
    # All T rows have disjoint support, one pivot each.
    T=lifts(T)
    pivots=[next(i for i,t in enumerate(row) if t) for row in T]
    def proj(w):
        a=list(w)
        for j,row in zip(pivots,T):
            a=[x-y*(a[j]//row[j]) for x,y in zip(a,row)]
        return [v for i,v in enumerate(a) if i not in pivots]
    return g.standardized((u,g.flat(proj(x) for x in g.matrix(w,27))) for u,w in pairs)


def cube_extra(spec,seed,colour=lambda i,j,k:i^j^k):
    S,V,T=[spec[k] for k in ('S','V','T')]
    a=len(S);b=len(V)
    pairs=g.tetra_base(colour)[0]
    t=orient_to(seed,(min(3,a),max(a,3),b),(3,a,b))
    for u,v,w in t:
        pairs.append((g.flat(g.mul(g.matrix(u,a),S)),g.flat(g.mul(g.matrix(w,b),V))))
    return recover(3,8,27-len(T),reduced(pairs,T),True)


def det56(T):
    X=[[0,1,0,1,0,0],[0,2,-1,0,0,1]]
    dual=X+[eye(6)[i] for i in [0,3,4,5]]
    rows=[]
    for I0 in it.product(range(6),repeat=3):
        if sum(i<2 for i in I0)<2:
            continue
        row=[]
        for J in it.product(range(2),repeat=3):
            w=g.kron(*(dual[i][3*j:3*j+3] for i,j in zip(I0,J)))
            row.extend(dot(w,t) for t in T)
        rows.append(row)
    return determinant(rows)


def compare(shape,t,balanced=False):
    if not balanced:
        t=enc.balanced(t)
    fmt='x'.join(map(str,shape))
    filename=read_json('../plan.json')['nodes'][fmt]['path']
    raw=''.join(' '.join(map(str,g.flat(line)))+'\n' for line in t).encode()
    if raw!=gzip.decompress((root/filename).read_bytes()):
        raise ValueError(f'coefficient mismatch for {fmt}')
    print('MATCH',fmt,len(t),flush=True)


def prior():
    data=read_json('prior348.json')
    def norm(t):
        z=tuple(g.primitive(v) for v in t)
        s=math.prod(next(F(x,y) for x,y in zip(v,w) if y) for v,w in zip(t,z))
        return z,s
    t=grid8()
    for entry,(u,v,w) in zip(t,zip(data['u'],data['v'],data['w'],strict=True),strict=True):
        doc=[list(map(F,r)) for r in (u,v,w)]
        doc[2]=g.flat(g.transpose(g.matrix(doc[2],3)))
        if norm(entry)!=norm(doc):
            raise ValueError('prior result')
    compare((3,4,8),t)


def cubes():
    T=read_json('choice.json')
    det = det56(T)
    if det != 4096:
        raise ValueError('unexpected quotient determinant')
    print('determinant 56x56', det, flush=True)
    t=build(T)
    compare((3,8,20),t)
    for d in [1,2]:
        compare((3,8,20-d),compress(t,d))
    for n,f in [(21,'2x3x4_20.txt'),(22,'3x4x4_38.txt'),(23,'3x4x6_54.txt')]:
        p=(root/'construction/seeds'/f if n!=22 else HERE.parent/'inputs'/f)
        g.SEEDS[f]=(p,hashlib.sha256(p.read_bytes()).hexdigest())
        t=cube_extra(read_json(f'rect{n}.json'),g.read(f))
        compare((3,8,n),t)


def planes():
    for a in cases:
        n,d=a[:2]
        t=solve(*a)
        if (n,n*n-d)==(7,43):
            print('DIRECT 4x7x43',len(t),'replaced by a sum')
            if len(t)!=849:
                raise ValueError('unexpected count')
        else:
            compare((4,n,n*n-d),t)
    for n,q in [(5,1),(7,1),(7,2)]:
        groups=read_json(f'{n}_{q}.json')
        d=len(groups)
        compare((4,n,n*n-d),solve(n,d,[],0,groups=groups))
    compare((4,7,37),solve(7,12,[],0,[(0,j) for j in range(4)],41))


def symmetric():
    from symmetric import series
    for k,n,r,t in series():
        if len(t)!=r:
            raise ValueError((k,n,r,len(t)))
        compare((4,k,n),t,True)


if __name__=='__main__':
    tasks={'prior':prior,'cubes':cubes,'planes':planes,'symmetric':symmetric}
    for cmd in sys.argv[1:] or tasks:
        tasks[cmd]()

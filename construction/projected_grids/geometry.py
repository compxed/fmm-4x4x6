"""Reconstruct multiplication by fitting the B forms to pairs (U, W).
All indices in the code are zero-based, except the displayed match lists.
Python 3.10+, standard library only.
"""
from fractions import Fraction as F
from itertools import product, permutations
from math import gcd, lcm, comb, prod
from pathlib import Path
from functools import lru_cache

import csv
import hashlib

ROOT = Path(__file__).resolve().parent

with (ROOT / 'sources.csv').open() as f:
    SEEDS = {Path(r['file']).name:(ROOT.parents[1]/r['file'],r['sha256']) for r in csv.DictReader(f)}


def require(test, msg):
    if not test:
        raise ValueError(msg)


@lru_cache(maxsize=24000)
def number(x):
    return int(x) if '/' not in x else F(x)


def read(name, dims=None):
    if dims is None:
        dims = tuple(map(int, name.split('_')[0].split('x')))
    m, k, n = dims
    terms = []
    path,digest = SEEDS[name]
    raw = path.read_bytes()
    require(hashlib.sha256(raw).hexdigest()==digest, f'Input hash differs: {name}')
    for line in raw.decode('ascii').splitlines():
        if line.startswith('#') or not line.strip():
            continue
        r = list(map(number, line.replace('|',' ').split()))
        a, b = m*k, k*n
        require(len(r) == a+b+m*n, name)
        terms.append((r[:a], r[a:a+b], r[a+b:]))
    return terms


def matrix(row, width):
    return [row[i:i+width] for i in range(0,len(row),width)]


def transpose(mat):
    return list(zip(*mat))


def flat(mat):
    return [x for row in mat for x in row]


def mul(a,b):
    return [[sum(x*y for x,y in zip(row,col,strict=True) if x and y)
             for col in zip(*b)] for row in a]


def kron(*arrays):
    return [prod(t) for t in product(*arrays)]


def primitive(row):
    d = lcm(*(x.denominator for x in row))
    a = [x.numerator*(d//x.denominator) for x in row]
    g = gcd(*a)
    require(g, 'zero factor')
    if next(x for x in a if x) < 0:
        g = -g
    return tuple(x//g for x in a)


def oriented(name, target):
    dims = tuple(map(int, name.split('_')[0].split('x')))
    pi = next(a for a in permutations(range(3)) if tuple(dims[i] for i in a)==target)
    axes = [(0,1),(1,2),(0,2)]
    for term in read(name):
        def pick(i,j):
            x,y = pi[i],pi[j]
            a,b = sorted((x,y))
            f = term[axes.index((a,b))]
            return f if x < y else flat(transpose(matrix(f,dims[b])))
        yield tuple(pick(i,j) for i,j in axes)


def eliminate(rows, limit=None):
    """Integer echelon form. When limit is given, stop after that many pivots."""
    pivots = {}
    for row in rows:
        while row:
            j = min(row)
            if j not in pivots:
                require(limit is None or j < limit, 'inconsistent right-hand side')
                pivots[j] = row
                break
            ref = pivots[j]
            a,b = row[j],ref[j]
            h = gcd(a,b)
            a //= h
            b //= h
            if b != 1:
                row = {k:b*x for k,x in row.items()}
            for k,y in ref.items():
                z = row.get(k,0)-a*y
                if z:
                    row[k] = z
                else:
                    row.pop(k,None)
            if row:
                h = gcd(*row.values())
                if h>1:
                    row = {k:x//h for k,x in row.items()}
        if len(pivots) == limit:
            break
    return pivots


def recover(m,k,n,pairs):
    """Solve (U_t tensor W_t) V_t = I_m tensor E_jl for all j,l at once.
    Solve a full-rank subsystem. verify.py separately checks every equation.
    """
    r = len(pairs)
    width = m*n
    rows = [{} for _ in range(m*k*width)]
    for t,(a,b) in enumerate(pairs):
        require((len(a),len(b)) == (m*k,width),'bad pair size')
        y = [(e,val) for e,val in enumerate(b) if val]
        for j,u in enumerate(a):
            if u:
                base = j*width
                for e,x in y:
                    rows[base+e][t] = u*x
    for i,j,l in product(range(m),range(k),range(n)):
        rows[(i*k+j)*width+i*n+l][r+j*n+l] = 1
    pivots = eliminate(sorted(rows,key=len),r)
    require(len(pivots) == r, 'dependent pairs')
    ans = [None]*r
    for i in reversed(range(r)):
        row = pivots[i]
        val = [row.get(r+j,0) for j in range(k*n)]
        for h,x in row.items():
            if i<h<r:
                for j,y in enumerate(ans[h]):
                    if y:
                        val[j] -= x*y
        ans[i] = [F(x,row[i]) if x else 0 for x in val]
        require(any(ans[i]),'unused pair')
    return [(u,ans[i],w) for i,(u,w) in enumerate(pairs)]


def standardized(pairs):
    return [(primitive(u), primitive(w)) for u,w in pairs]


def merge(base,extra,expected):
    out = list(base)
    index = {x:i+1 for i,x in enumerate(base)}
    matches = {}
    for i,pair in enumerate(extra,1):
        if pair in index:
            matches[i] = index[pair]
        else:
            out.append(pair)
    require(matches==expected,('frame alignment',matches))
    return out


# Each list below is a group of undirected edges. A group represents the
# sum of q_i q_j^T + q_j q_i^T for its edges.
EDGES = {
    4: [[(0,1),(0,2)],[(0,3),(1,3)]],
    5: [[(0,1),(1,2)],[(0,2),(1,3)],[(0,3),(1,4)],[(2,4),(0,4)],[(3,4),(2,3)]],
    6: [[(0,1),(0,3),(2,4)],[(0,2),(3,4),(4,5)],[(2,5),(2,3),(0,4)],
        [(0,5),(1,2),(1,4)],[(1,5),(3,5),(1,3)]]
}


def spaces(n,alt=False):
    if alt:
        import json
        require(n==6,'alternate lift')
        raw = json.loads((ROOT/'projection6.json').read_text())
        return raw['S'],raw['T']
    if n==4:
        S = [[1,1,1,1],[1,-1,-1,1]]
        q = [[z**i for i in range(4)] for z in [0,1,-1,2]]
        T = [kron(q[i],q[i]) for i in (1,2)]
    else:
        S = ([[1,0,0,1],[0,1,1,0]] if n==5 else
             [[1,0,0,0],[0,0,0,1],[0,1,1,0]])
        q = [[int(i==j) for j in range(n)] for i in range(n)]
        T = []
    for group in EDGES[n]:
        T.append([sum(q[i][h]*q[j][l]+q[j][h]*q[i][l] for i,j in group)
                  for h,l in product(range(n),repeat=2)])
    return S,T


def grid_input(n):
    if n == 4:
        return read('scheme_4x4x16_rank184.txt',(4,4,16))
    name = {5:'4x5x25_360.txt',6:'4x6x36_614.txt'}[n]
    return list(oriented(name,(n,4,n*n)))


def projected_pairs(n,alt=False,projection=None):
    S,T = projection or spaces(n,alt)
    if n==4:
        # Send two projective frames of the interpolation scheme to the
        # corresponding frames of the 4 x 4 grid. The matrices are 6H and
        # H^(-1), the common scale is removed by primitive().
        H = [[0,-1,0,0],[0,0,0,1],[0,0,-2,0],[-3,0,0,0]]
        G = [[0,0,0,-2],[-6,0,0,0],[0,0,-3,0],[0,6,0,0]]
        require(mul(H,G)==[[6*int(i==j) for j in range(4)] for i in range(4)],'H')
        factors = [(transpose(mul(matrix(u,4)[::-1],G)),mul(H,matrix(v,4)))
                   for u,v,w in read('2x4x4_26.txt')]
    else:
        name = {5:'2x5x5_40.txt',6:'3x5x6_68.txt'}[n]
        factors = [(matrix(u,len(S)),matrix(w,len(T)))
                   for u,v,w in oriented(name,(n,len(S),len(T)))]
    return standardized((flat(mul(a,S)),flat(mul(b,T))) for a,b in factors)


def grid_pairs(n,alt=False,projection=None):
    data = grid_input(n)
    count = 2*n*n*(n+1)
    skew = comb(n,3)
    fixed = standardized((u,w) for u,_,w in data[:count])
    tail = standardized((u,w) for u,_,w in data[-skew:])
    extra = projected_pairs(n,alt,projection)
    if n==4:
        matches = {1:50,5:26,9:25,10:49,13:27,14:51,17:28,18:52}
        return merge(fixed,extra,matches)+tail
    return merge(fixed+tail,extra,{})


def grid(n,alt=False):
    terms = recover(n,4,n*n,grid_pairs(n,alt))
    if n>4:
        terms = [(flat(transpose(matrix(u,4))),w,v) for u,v,w in terms]
    return terms


def cube0():
    """2 x 8 x 8. A 3 x 3 x 3 grid with two products at each vertex."""
    P = [(1,0),(0,1),(1,1)]
    def J(v):
        return v[1],-v[0]
    nodes,lines = [],[]
    for idx in product(range(3),repeat=3):
        X = kron(*(P[j] for j in idx))
        a,b = [P[j] for j in range(3) if j!=sum(idx)%3]
        nodes.extend([(kron(a,X),kron(J(b),X)),(kron(b,X),kron(J(a),X))])
    for h in range(3):
        for i,j in product(range(3),repeat=2):
            c = (i+j)%3
            x,y,z = [P[(c+t)%3] for t in range(3)]
            d = x[0]*z[1]-x[1]*z[0]
            e = z[0]*y[1]-z[1]*y[0]
            # Columns of U are d*y, -e*x, with W = J U.
            u = [[d*y[t],-e*x[t]] for t in range(2)]
            w = [u[1],[-v for v in u[0]]]
            def along(row):
                args = [P[i],P[j]]
                args.insert(h,row)
                return kron(*args)
            lines.append((flat(map(along,u)),flat(map(along,w))))
    return standardized(nodes+lines)


def cube():
    S = [[1,-1,-1,-1,-1,1,1,0],[1,0,0,0,0,0,0,0],[-1,1,1,1,1,-1,-1,1]]
    T = [[-1,-1,-1,0,0,0,-1,-1],[2,1,-1,-1,0,0,1,0],
         [1,1,-1,-1,0,0,1,1],[1,1,-1,-1,0,0,1,0]]
    H = [[0,1],[1,1]]
    G = [[-1,1],[1,0]]
    extra = standardized((flat(mul(mul(H,matrix(u,3)),S)),flat(mul(mul(G,matrix(w,4)),T)))
                         for u,v,w in read('2x3x4_20.txt'))
    return recover(2,8,8,merge(cube0(),extra,{1:1,5:2,9:27,11:28}))


def restrict(data,n,remove):
    keep = [i for i in range(n) if i not in remove]
    def cut(row):
        return [r[i] for r in matrix(row,n) for i in keep]
    out = [(u,cut(v),cut(w)) for u,v,w in data]
    return [t for t in out if all(any(g) for g in t)]


def cut15(terms):
    # First column projection along r with dual e_0. Coordinate 0 is dropped.
    r = [4,-2,-4,2,-2,1,2,-1,-4,2,4,-2,2,-1,-2,1]
    result = []
    for u,v,w in terms:
        a = [row[j]-F(row[0]*r[j],r[0]) for row in matrix(v,16) for j in range(1,16)]
        b = [row[j] for row in matrix(w,16) for j in range(1,16)]
        if any(a) and any(b):
            result.append((u,a,b))
    return result


def tetra_frame(perm):
    """Transport the fifteen terms on one line to its four simplex labels."""
    G0 = Q3[:3]+[[-1,-1,-1]]
    # C maps e_i to g_{perm(i)}. Its inverse maps e_i to g_{perm^-1(i)}.
    require(sorted(perm)==[0,1,2,3],'colouring is not Latin')
    C = transpose([G0[i] for i in perm[:3]])
    Ci = transpose([G0[perm.index(i)] for i in range(3)])
    H = mul(C,[[0,0,-1],[0,-1,0],[-2,0,0]])
    G = mul([[0,0,-1],[0,-2,0],[-2,0,0]],Ci)
    require(mul(H,G)==[[2*int(i==j) for j in range(3)] for i in range(3)],'tetrahedron')
    V = [[0,1],[-1,0]]
    D = [[1,0,0],[0,1,0],[0,0,-2]]
    return [(transpose(mul(V,mul(matrix(u,3),G))),mul(mul(H,matrix(v,3)),D))
            for u,v,w in read('2x3x3_15_interp.txt')]


P3 = [[1,0],[0,1],[1,1],[1,-1]]
Q3 = [[1,0,0],[0,1,0],[0,0,1],[1,1,1]]


def tetra_base(colour=lambda i,j,k:(i+j+k)%4):
    F0 = Q3[:3]+[[0,0,0]]
    G0 = Q3[:3]+[[-1,-1,-1]]
    nodes = []
    for I in product(range(4),repeat=3):
        h = colour(*I)
        for j in range(4):
            if j != h:
                f = [x-y for x,y in zip(F0[j],F0[h])]
                nodes.append((kron(f,*(P3[i] for i in I)),kron(G0[j],*(Q3[i] for i in I))))
    nodes = standardized(nodes)
    pos = {p:i for i,p in enumerate(nodes)}
    line_indices = []
    frames = {}
    pairs = nodes.copy()
    for h,i,j in product(range(3),range(4),range(4)):
        def along(M,frame):
            b = [frame[i],frame[j]]
            return flat(kron(*b[:h],row,*b[h:]) for row in M)
        perm = tuple(colour(*([i,j][:h]+[k]+[i,j][h:])) for k in range(4))
        if perm not in frames:
            frames[perm] = tetra_frame(perm)
        line = standardized((along(u,P3),along(w,Q3)) for u,w in frames[perm])
        matched = [pos[p] for p in line[:12]]
        require(len(set(matched))==12,'missing vertex')
        line_indices.append(matched+list(range(len(pairs),len(pairs)+3)))
        pairs.extend(line[12:])
    require(len(pairs)==336,'incorrect grid')
    return pairs,line_indices


def tetra_projection():
    # Signed one-based coordinates, expanded to seven vectors in Q^27.
    groups = [[-6,-18,-22],[5,12],[-1,10,26],[4,11],[3,14,-20],
              [7,16,-23],[-2,-8,-19,-25]]
    return [[int(i in group)-int(-i in group) for i in range(1,28)] for group in groups]


def tetra(colour=lambda i,j,k:(i+j+k)%4):
    pairs,_ = tetra_base(colour)
    T = tetra_projection()
    small = read('3x4x7_63.txt')
    for h in range(2):
        for u,v,w in small:
            a = flat([0]*(4*h)+row+[0]*(4-4*h) for row in matrix(u,4))
            b = flat(mul(matrix(w,7),T))
            pairs.append((primitive(a),primitive(b)))
    return recover(3,8,27,pairs)


def cut26(terms):
    out = []
    for u,v,w in terms:
        a = [r[j]+(r[12] if j==14 else 0) for r in matrix(v,27) for j in range(27) if j!=12]
        b = [r[j] for r in matrix(w,27) for j in range(27) if j!=12]
        if any(a) and any(b):
            out.append((u,a,b))
    return out


def cut34(data):
    t = restrict(data,36,[7,31])
    require(len(t)==574,'first cut')
    i,j,k = 248,277,376
    a,b,c = [list(kron(t[h][0],t[h][2])) for h in (i,j,k)]
    require(all(x-15*y==30*z for x,y,z in zip(a,b,c,strict=True)), 'linear relation')
    for h,scale in [(i,F(1,30)),(j,F(-1,2))]:
        u,v,w = t[h]
        t[h] = (u,[x+scale*y for x,y in zip(v,t[k][1],strict=True)],w)
    del t[k]
    return t

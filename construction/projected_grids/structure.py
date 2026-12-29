"""Exact geometric checks, separate from the independent verifier of the exports."""
from geometry import (primitive,grid_input,kron,standardized,eliminate,require,
                      projected_pairs,spaces,cube0,flat)
from math import comb
from itertools import product,combinations,combinations_with_replacement


def nz(vec):
    return [(i,x) for i,x in enumerate(vec) if x]


def source_pairs(pairs):
    return [{i*len(w)+j:x*y for i,x in nz(u) for j,y in nz(w)} for u,w in pairs]


def rank(rows):
    return len(eliminate([x.copy() for x in sorted(rows,key=len)]))


def plus(a,b,sgn=1):
    return [x+sgn*y for x,y in zip(a,b,strict=True)]


def eye(n):
    return [[int(i==j) for j in range(n)] for i in range(n)]


def scalar(m,k,n,X):
    # Scalar copy I_m tensor X in U,W pairing order
    return {(i*k+j)*m*n+i*n+l:x for h,x in nz(X)
            for j,l in [divmod(h,n)] for i in range(m)}


def grid_test(n):
    z = [0,1,-1,2,-2,3,-3][:n+1]
    if n==4:
        pp = [[1,x] for x in z]
        qq = [[x**i for i in range(n)] for x in z]
    else:
        pp = [[x+2,2-x] for x in z]
        # Lagrange values at the extra node, with a common scale removed.
        from fractions import Fraction
        from math import prod
        qq = eye(n)+[primitive([prod(Fraction(z[n]-b,a-b) for b in z[:n] if a!=b)
                                 for a in z[:n]])]
    H = [kron(a,b) for a,b in zip(pp,qq,strict=True)]
    D = 2*n
    unit = eye(D)
    require(rank([dict(nz(t)) for t in H])==n+1,'node rank')
    def shuffled(x,y):
        return [x[i*n+j]*y[k*n+l] for i,k,j,l in
                product(range(2),range(2),range(n),range(n))]
    def sc(x):
        return scalar(n,4,n*n,x)
    raw = grid_input(n)
    nodes = n*(n+1)**2
    group = comb(n,2)
    total = nodes+2*(n+1)*group
    fixed = standardized((u,w) for u,_,w in raw[:total])
    N = source_pairs(fixed)
    for h,i in product(range(2),range(n+1)):
        line = [r for r in range(nodes) if divmod(r//n,n+1)[h]==i]
        first = nodes+(h*(n+1)+i)*group
        line.extend(range(first,first+group))
        X = [N[r] for r in line]
        Y = [sc(shuffled(H[i],e) if h==0 else shuffled(e,H[i])) for e in unit]
        require(rank(X)==rank(X+Y)==len(X),('line',n,h,i))
    # Work in the quotient by K tensor E + E tensor K. Avoid a change of basis.
    ker = [dict(nz(shuffled(a,b))) for x,y in [(H,unit),(unit,H)] for a in x for b in y]
    mod = rank(ker)
    require(D*D-mod==(n-1)**2,'square')
    s = [plus(shuffled(x,y),shuffled(y,x)) for x,y in combinations_with_replacement(unit,2)]
    a = [plus(shuffled(x,y),shuffled(y,x),-1) for x,y in combinations(unit,2)]
    ds,da = comb(n,2),comb(n-1,2)
    require(rank(N)==total,'node and line independence')
    require(rank(N+list(map(sc,s)))==total+ds,'symmetric rank')
    require(rank(N+list(map(sc,a)))==total+da,'alternating rank')
    require(rank(N+list(map(sc,s+a)))==total+ds+da,'combined rank')
    for alt in ([False,True] if n==6 else [False]):
        S,T = spaces(n,alt)
        H0 = [dict(nz(kron(x,y))) for x,y in product(S,T)]
        require(rank(ker+H0)==mod+ds,'projected rank')
        require(rank(ker+H0+[dict(nz(x)) for x in s])==mod+ds,'projection image')
        # Check the alternating part independently, using old alternating pairs.
        tail = source_pairs(standardized((u,w) for u,v,w in raw[-comb(n,3):]))
        require(rank(N+tail+list(map(sc,a)))==rank(N+tail),'alternating coverage')
        extra = source_pairs(projected_pairs(n,alt))
        require(rank(N+extra+list(map(sc,s)))==rank(N+extra),'symmetric coverage')
    print(f'n={n}: checked {2*(n+1)} lines, base {total}, quotient {ds}+{da}',flush=True)


def cube_test():
    P = [(1,0),(0,1),(1,1)]
    H = [kron(x,x) for x in P]+[[0,1,-1,0]]
    def sc(idx):
        # I_2 tensored with a Kronecker product of three 2 x 2 matrices
        X = [H[idx[0]][2*i+r]*H[idx[1]][2*j+s]*H[idx[2]][2*k+t]
             for i,j,k,r,s,t in product(range(2),repeat=6)]
        return scalar(2,8,8,X)
    N = source_pairs(cube0())
    require(rank(N)==81,'grid rank')
    counts,incs = [],[]
    for h in range(4):
        rows = [sc(idx) for idx in product(range(4),repeat=3) if idx.count(3)==h]
        counts.append(len(rows))
        incs.append(rank(N+rows)-rank(N))
        N += rows
    require(incs==[0,0,9,1], 'mixed quotient')
    print('2x8x8, scalar slices by number of skew factors',counts,'increments',incs)



def tetra_test():
    from geometry import tetra_base, tetra_projection, P3, Q3
    pairs, lines = tetra_base()
    N = source_pairs(pairs)
    H = [kron(p,q) for p,q in zip(P3,Q3)]
    def shuffle(terms):
        return [terms[0][i*3+j]*terms[1][k*3+l]*terms[2][r*3+s]
                for i,k,r,j,l,s in product(range(2),range(2),range(2),
                                           range(3),range(3),range(3))]
    def sc(x):
        return scalar(3,8,27,x)
    require(rank([dict(nz(t)) for t in H])==4,'tetrahedron node rank')
    for axis,i,j in product(range(3),range(4),range(4)):
        rows = [N[t] for t in lines[axis*16+i*4+j]]
        targets = []
        for e in eye(6):
            args = [H[i],H[j]]
            args.insert(axis,e)
            targets.append(sc(shuffle(args)))
        require(rank(rows)==rank(rows+targets)==15,'tetrahedron line')
    # K has dimension four and a complement L has dimension two.
    # The stages covered by the lines have zero or one L factors.
    targets = [sc(kron(e,t)) for e,t in product(eye(8),tetra_projection())]
    require(rank(N)==336 and rank(N+targets)==392,'tetrahedron quotient')
    require(rank(N+[sc(x) for x in eye(216)])==392,'scalar slice span')
    print('3x8x27: checked 48 lines, base 336, quotient 48+8, projection rank 56')


if __name__=='__main__':
    tetra_test()
    cube_test()
    for n in (4,5,6):
        grid_test(n)

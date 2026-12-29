"""Small certificates for the Latin-cube construction over Q."""
from itertools import permutations, product
from geometry import (P3,Q3,primitive,require,standardized,tetra_frame,tetra_projection,
                      tetra,cut26,kron,flat,ROOT)
from structure import eye,rank,scalar,source_pairs,nz
from tempfile import TemporaryDirectory
from pathlib import Path
from build import balanced
import sys
sys.path.insert(0,str(ROOT.parents[1]))
from verify import check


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
                require(not rem,'Bareiss division')
        d = a[j][j]
    return sign*a[-1][-1]


def line_permutations():
    F0 = Q3[:3]+[[0,0,0]]
    G0 = Q3[:3]+[[-1,-1,-1]]
    for pi in permutations(range(4)):
        node_pairs = []
        for i,h in enumerate(pi):
            for j in range(4):
                if j==h:
                    continue
                f = [x-y for x,y in zip(F0[j],F0[h])]
                node_pairs.append((kron(f,P3[i]),kron(G0[j],Q3[i])))
        line = standardized((flat(a),flat(b)) for a,b in tetra_frame(pi))
        require(set(standardized(node_pairs))==set(line[:12]),('vertex mismatch',pi))
        L = source_pairs(line)
        require(rank(L)==rank(L+[scalar(3,2,3,e) for e in eye(6)])==15,('line mismatch',pi))
    print('All 24 permutations give the required 12 pairs and 3 line corrections.')


def certificate():
    H = [kron(p,q) for p,q in zip(P3,Q3)]
    X = [[0,1,0,1,0,0],[0,2,-1,0,0,1]]
    dot = lambda x,y:sum(a*b for a,b in zip(x,y,strict=True))
    require(all(dot(a,b)==0 for a,b in product(H,X)),'annihilator')
    dual = X+[eye(6)[i] for i in [0,3,4,5]]
    require(abs(determinant(dual))==1,'basis')
    T = tetra_projection()
    rows = []
    for I in product(range(6),repeat=3):
        if sum(i<2 for i in I)<2:
            continue
        row = []
        for J in product(range(2),repeat=3):
            w = kron(*(dual[i][3*j:3*j+3] for i,j in zip(I,J)))
            row.extend(dot(w,t) for t in T)
        rows.append(row)
    result = determinant(rows)
    require(result==2**27,'projection determinant')
    print(f'{len(rows)} x {len(rows)} projection determinant = {result} = 2^27.')


def examples():
    # Verify the two other colourings using the independent file checker.
    for name,fn in [('xor',lambda i,j,k:i^j^k),('mixed',lambda i,j,k:((i^j)+k)%4)]:
        raw = tetra(fn)
        with TemporaryDirectory() as d:
            for n,r,terms in [(27,462,raw),(26,452,cut26(raw))]:
                require(len(terms)==r,'count')
                file = Path(d)/f'3x8x{n}_{r}.txt'
                file.write_text(''.join(' '.join(map(str,flat(t)))+'\n' for t in balanced(terms)))
                print(name,n,r,check(file,3,8,n,r),'exact equations')


if __name__=='__main__':
    line_permutations()
    certificate()
    examples()

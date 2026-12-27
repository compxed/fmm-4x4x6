"""Reconstruct the proposed (4,4,6) scheme independently from its three sign matrices.
Run: python3 check_446.py  (requires SymPy). Optional: --save FILE writes t=1.
Lists of coefficients are flattened in row-major order throughout.
"""
from itertools import combinations, product
import sympy as sp

t = sp.Symbol("t", nonzero=True)
def signs(s):
    return sp.Matrix([[{"+":1, "0":0, "-":-1}[v] for v in row] for row in s.split()])

G1 = signs("""
+000+++0
++0++000
-0+0-00+
-0++0-00
--+000+0
++000+0+
0-00+0+-
00+00+++
000++-0-
0+++000+
0-0-0++0
00+++0+0""")
G2 = signs("""
++++++000000
+0++000+-0-0
++000+-0++00
+000-0-+0+-0
000++++000++
0--0-00+0+0+
00-00+00++++
0-0+00++-00+""")
G3 = signs("""
+00000+++000
0+0000-000++
00+00000+-0+
000+000-00--
0000+0++0+00
00000-00+--0
-000+-0000-0
-0+0+000000+
++0+0000+000
0-+00++00000
00++0+0-0000
0+0++0000+00""")
for ij in [(2,11),(5,10),(6,10),(7,11),(10,3),(10,7)]:
    G3[ij] *= t
for ij in [(9,2),(9,5)]:
    G3[ij] /= t

def factor(G, rank):
    basis = G[:, :rank]
    pivots = G.subs(t,1).T.rref()[1]
    sub = basis[list(pivots),:]
    assert sub.det() in (-2,-1,1,2,4,-4)
    basis = basis*sub.inv()
    coords = G[list(pivots),:]
    assert (basis*coords - G).applyfunc(sp.expand).is_zero_matrix
    return basis, coords

def construct():
    xi, x = factor(G1,4)
    eta, y = factor(G2,4)
    zeta, z = factor(G3,6)
    P, Q, R = range(8), range(12), range(12)
    triangles, A, B, C = [], {}, {}, {}
    for p,q,r in product(P,Q,R):
        a,b,c = G1[q,p], G2[p,r], G3[r,q]
        if a*b*c == 0:
            continue
        u = xi[q,:].T * y[:,r].T
        v = eta[p,:].T * z[:,q].T
        w = x[:,p] * zeta[r,:]
        triangles.append((u,v,w/(a*b*c)))
        A[p,r], B[r,p], C[q,r] = u/(a*b), v/(b*c), w/(c*a)
    assert len(triangles) == len(A) == len(C) == 48
    blocks = []
    for r,s in combinations(R,2):
        ps = [p for p in P if G2[p,r]*G2[p,s]]
        qs = [q for q in Q if G3[r,q]*G3[s,q]]
        if len(ps)==len(qs)==2:
            p,h = ps
            blocks.append(([A[i,r]-A[i,s] for i in ps],
                           [B[j,p]-B[j,h] for j in (r,s)],
                           [C[k,r]-C[k,s] for k in qs]))
    assert len(blocks) == 12
    return triangles, blocks

# Coefficients recovered by solving at t=1,2. Their proposed t-dependence
# is checked as an identity below. Blocks follow lexicographic (r,s) order.
# In each row the fast index is k, then j, then i. Entries give signs of 4*w.
def scheme():
    terms, blocks = construct()
    S = signs("""
++---+-+
-----++-
-+-+--++
+-+---++
++--+-+-
++--+-+-
++++-++-
+--+++++
-+-+--++
-+-+++--
+--+----
-+-+++--""")
    for h,(aa,bb,cc) in enumerate(blocks):
        for i in range(2):
            W = S[h,4*i:4*i+4].reshape(2,2)/4
            if h in (5,8):
                W[:,1] *= t
            if h==6:
                W[1,:] *= t
            if h==11:
                W[0,:] /= t
            assert W.det()==0
            v = bb[0] + (W[1,0]/W[0,0])*bb[1]
            w = W[0,0]*cc[0] + W[0,1]*cc[1]
            terms.append((aa[i],v,w))
    assert len(terms)==72
    return [tuple(m.applyfunc(sp.expand) for m in term) for term in terms]

def verify(terms):
    # Collect Laurent coefficients of 4 times the tensor. Only integers
    # are used to accumulate them, including all negative powers.
    def sparse(m,scale):
        for pos,c in enumerate(m):
            for summand in sp.Add.make_args(sp.expand(scale*c)):
                if not summand:
                    continue
                coeff,exp=summand.as_coeff_exponent(t)
                assert coeff.is_Integer and exp in (-1,0,1)
                yield pos,int(exp),int(coeff)
    result=[[0]*7 for _ in range(16*24*24)]
    for u,v,w in terms:
        for (a,e,x),(b,f,y),(c,g,z) in product(sparse(u,1), sparse(v,1), sparse(w,4)):
            result[(a*24+b)*24+c][3+e+f+g] += x*y*z
    for a,b,c in product(range(16),range(24),range(24)):
        i,j = divmod(a,4)
        k,l = divmod(b,6)
        m,n = divmod(c,6)
        expected = 4*int(i==m and j==k and l==n)
        assert result[(a*24+b)*24+c]==[0,0,0,expected,0,0,0],(a,b,c)
    print("OK: 48 + 12*2 = 72 terms. All 9216 Brent equations hold in Z[1/2,t,1/t].")

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so assertions are active.")
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--save",help="Save 72 rows of 16 + 24 + 24 coefficients at t=1.")
    args=parser.parse_args()
    terms=scheme()
    verify(terms)
    fixed=[tuple(m.subs(t,1) for m in term) for term in terms]
    from collections import Counter
    counts = [sum(len(m.todok()) for m in ms) for ms in zip(*fixed)]
    types = Counter(tuple(m.rank() for m in term) for term in fixed)
    assert counts == [366,411,352]
    assert types == {(1,1,1):48,(2,2,2):24}
    print("Nonzeros at t=1:",counts)
    print("Matrix ranks at t=1:",dict(types))
    if args.save:
        with open(args.save,'w',encoding='ascii') as out:
            for term in fixed:
                print(*(c for m in term for c in m),file=out)

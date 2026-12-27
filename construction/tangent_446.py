"""Exact tangent-space check at t=1. Put next to check_446.py and run with Python 3.
All rational entries have power-of-two denominators. A nonzero minor mod 3
proves an equally large nonzero minor over Q. Two independent lower bounds
sum to the number of variables, so both ranks over Q are exact.
"""
from check_446 import scheme, verify, t, sp
from itertools import product

def encode(pairs):
    # A vector over F3 is encoded by disjoint bit sets for +1 and -1.
    pos, neg = 0, 0
    for i, x in pairs:
        if x % 3 == 1:
            pos |= 1 << i
        elif x % 3 == 2:
            neg |= 1 << i
    return pos, neg

def rank3(columns):
    pivots = {}
    for a,b in columns:
        while a or b:
            k = max(a.bit_length(), b.bit_length())
            if b.bit_length()==k:
                a,b = b,a
            if k not in pivots:
                pivots[k] = (a,b)
                break
            c,d = pivots[k]
            # Subtract (c,d). 1-(-1)=-1 and -1-1=1 modulo three.
            z, w = ~(a|b), ~(c|d)
            a,b = (a&w)|(z&d)|(b&c), (b&w)|(z&c)|(a&d)
    return len(pivots)

def mod3(x):
    p,q = x.as_numer_denom()
    return int(p)*pow(int(q),-1,3)%3

def brent_columns(terms):
    for term in terms:
        factors = [[(i,mod3(x)) for i,x in enumerate(m) if x] for m in term]
        for j,size in enumerate((16,24,24)):
            for idx in range(size):
                # Differentiate by replacing one factor with a unit vector.
                data = factors.copy()
                data[j] = [(idx,1)]
                yield encode((((a*24+b)*24+c), x*y*z)
                             for (a,x),(b,y),(c,z) in product(*data))

def flatten(terms):
    return encode((i,mod3(x)) for i,x in enumerate(
        c for term in terms for m in term for c in m) if x)

def trivial(terms):
    for i,(u,v,w) in enumerate(terms):
        for j in (0,1):
            # Rescale input j in this term, compensate on its output.
            yield encode([(64*i+16*j+k,mod3(x)) for k,x in enumerate((u,v)[j]) if x]
                         + [(64*i+40+k,-mod3(x)) for k,x in enumerate(w) if x])
    for h,size in enumerate((4,4,6)):
        for i,j in product(range(size),repeat=2):
            X,Y,Z = sp.zeros(4),sp.zeros(4),sp.zeros(6)
            (X,Y,Z)[h][i,j]=1
            # A -> P A Q^{-1}, B -> Q B R^{-1}; output -> P^{-1} C R.
            yield flatten((X.T*u-u*Y.T, Y.T*v-v*Z.T, -X*w+w*Z) for u,v,w in terms)

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run without -O.")
    family = scheme()
    verify(family)
    point = [tuple(m.subs(t,1) for m in term) for term in family]
    derivative = flatten(tuple(m.diff(t).subs(t,1) for m in term) for term in family)
    directions = list(trivial(point))
    d = rank3(directions)
    f = rank3(directions+[derivative])
    print("mod 3: scalings + basis changes:", d, "including family:", f, flush=True)
    j = rank3(brent_columns(point))
    print("mod 3: Jacobian rank:",j,"out of",72*64,flush=True)
    assert (d,f,j)==(209,210,4398)
    # The 212 infinitesimal group actions have at least three linear
    # dependencies: each scalar basis action duplicates term scalings.
    # All actions and the family derivative annihilate the differential
    # by the group identity and the symbolic family check.
    assert j+f==72*64
    print("Over Q: kernel dimension 210, trivial subspace 209, quotient 1.")

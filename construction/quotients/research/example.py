"""Nonminimal rectangle in the previously published 4x4x16 grid."""
from rebuild import g, it, source_pairs
from structure import rank, nz


def matrix_space(pairs):
    return [dict(nz(t)) for t in {g.primitive(g.kron(x,y)) for u,w in pairs
            for x,y in it.product(g.matrix(u,4),g.matrix(w,16)) if any(x) and any(y)}]


fixed=g.standardized((u,w) for u,_,w in g.grid_input(4)[:160])
S,V=g.spaces(4)
extra=g.projected_pairs(4)
E=matrix_space(fixed)
D=[dict(nz(g.kron(s,v))) for s in S for v in V]
grid=rank(E)
rect=rank(D)
combined=rank(E+D)
assert rank(D+matrix_space(extra))==rect
print('4x4x16 grid',grid,'rectangle',rect,'independent additions',combined-grid,
      'intersection',grid+rect-combined)
P,Q=map(source_pairs,(fixed,extra))
print('Pair overlap',rank(P)+rank(Q)-rank(P+Q),'direct matches',len(set(fixed)&set(extra)))
if (grid,rect,combined,rank(P)+rank(Q)-rank(P+Q),len(set(fixed)&set(extra)))!=(55,8,61,8,8):
    raise ValueError('unexpected overlap')

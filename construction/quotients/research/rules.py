"""Restrict a scheme on its last axis, then eliminate dependent U-W pairs exactly."""
from fractions import Fraction as F


def restrict(data,n,remove):
    keep=[j for j in range(n) if j not in set(remove)]
    out=[]
    for u,v,w in data:
        a=[v[i+j] for i in range(0,len(v),n) for j in keep]
        b=[w[i+j] for i in range(0,len(w),n) for j in keep]
        if any(a) and any(b):
            out.append((u,a,b))
    return out


def reduce_pairs(data,geo,n):
    # Relations after taking primitive representatives. All indices start at zero.
    relations={
        47:{35:{743:2,35:-3,424:1}},
        45:{28:{720:2,28:-5,406:-1}},
    }[n]
    raw=[]
    for i,(u,v,w) in enumerate(data):
        a,b=geo.primitive(u),geo.primitive(w)
        x=next(F(t,s) for t,s in zip(u,a) if s)
        y=next(F(t,s) for t,s in zip(w,b) if s)
        raw.append([a,[x*y*t if t else 0 for t in v],b])
    for i,r in sorted(relations.items()):
        for a in range(len(raw[i][0])):
            for b in range(len(raw[i][2])):
                v=sum(c*raw[j][0][a]*raw[j][2][b] for j,c in r.items())
                if v:raise ValueError((n,i,a,b,'failed pair relation'))
        for j,c in r.items():
            if j==i:continue
            if j<i:raise ValueError('relation order')
            mult=F(c,r[i])
            raw[j][1]=[v-mult*b if b else v for b,v in zip(raw[i][1],raw[j][1],strict=True)]
    print('pair relations',relations,flush=True)
    return [t for i,t in enumerate(raw) if i not in relations and any(t[1])]

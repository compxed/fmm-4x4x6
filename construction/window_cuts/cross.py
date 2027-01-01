"""Two sets of column deletions in the dual coordinates of a cyclic window."""
import argparse
import gzip
import json
import sys
from pathlib import Path
from itertools import product
from functools import lru_cache

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from construction.odd_windows.family import Frame, outer, sub, encode


def kernel(k,S,T):
    # The e labels are 0,...,k-1, the f labels are k,...,2k-1.
    keep = [m for m in range(k) if m not in T] + [k+n for n in range(k) if n not in S]

    def interval(x,y):
        return range(min(x,y),max(x,y)), (1 if y>=x else -1)

    @lru_cache(None)
    def F(m,n):
        v = [0]*(2*k)
        v[m%k] = 1
        seq,sign = interval(m,n)
        for t in seq:
            v[k+t%k] -= sign
        return [v[t] for t in keep]

    @lru_cache(None)
    def H(n,m):
        v = [0]*(2*k)
        v[k+n%k] = -1
        seq,sign = interval(n+1,m)
        for t in seq:
            v[t%k] += sign
        return [v[t] for t in keep]

    return F,H


def size(a,b,r):
    return min(r,0)-max(r-a,-b)+1


def bound(a,b,k,S,T):
    extra = sum(size(a,b,r)-2 for n in S for r in range(1-b,a) if (n+r)%k in T)
    return k*((a+1)*(b+1)-2)-(len(S)+len(T))*(a+b-1)-extra


def build(a,b,k,S,T,frames=(None,None),pivot=-1):
    if min(a,b)<1 or k<=max(a,b):
        raise ValueError("use a,b >= 1 and k > max(a,b)")
    S,T=set(S),set(T)
    if not (S|T).issubset(range(k)) or len(S)+len(T)>=2*k:
        raise ValueError("invalid cuts")
    if not __debug__:
        raise RuntimeError("run without -O")
    x,y = Frame(a,k,frames[0]),Frame(b,k,frames[1])
    F,H = kernel(k,S,T)
    width = 2*k-len(S)-len(T)
    rows,groups = [],{}
    for s,i,j in product(range(k),range(a+1),range(b+1)):
        if (i,j) in ((0,b),(a,0)):
            continue
        m,n = s+i,s+j
        U = sub(outer(x.prefix(m,s),y(s)),outer(x(s),sub(y(s),y.prefix(n,s))))
        V = sub(outer(y.dual(n,s),F(m,n)),outer(y.dual(n+1,s),F(m,n+1)))
        W = sub(outer(H(n,m+1),x.dual(m+1,s)),outer(H(n,m),x.dual(m,s)))
        if n%k in S or m%k in T:
            groups.setdefault((n%k,i-j),[]).append((len(rows),x.c(m,s),y.c(n,s)))
        rows.append([U,V,W])
    deleted = set()
    for (n,r),group in groups.items():
        assert len(group)==size(a,b,r)
        cut_f = n in S
        cut_e = (n+r)%k in T
        if cut_f and cut_e:
            # Both restricted factors are proportional across the group.
            # The entire sum vanishes. Check this directly with exact scalars.
            i,c,d = group[0]
            total = [0]*(a*b)
            for h,p,q in group:
                U,V,W = rows[h]
                assert not any(sub(V,rows[i][1],q/d))
                assert not any(sub(W,rows[i][2],p/c))
                total = sub(total,U,-p*q)
                deleted.add(h)
            assert not any(total)
            continue
        # An f cut gives a UV relation. An e cut gives a UW relation.
        j = 1 if cut_f else 2
        relation = {}
        for h,c,d in group:
            scale = c if cut_f else d
            vi = [(t,w) for t,w in enumerate(rows[h][j]) if w]
            for i,z in enumerate(rows[h][0]):
                if z:
                    for t,w in vi:
                        relation[i,t] = relation.get((i,t),0)+scale*z*w
        if any(relation.values()):
            raise ArithmeticError((n,r))
        p,cp,dp = group[pivot%len(group)]
        deleted.add(p)
        for h,c,d in group:
            if h!=p:
                mult=c/cp if cut_f else d/dp
                rows[h][3-j] = sub(rows[h][3-j],rows[p][3-j],mult)
    assert len(rows)-len(deleted)==bound(a,b,k,S,T)
    good = [row for h,row in enumerate(rows) if h not in deleted and all(map(any,row))]
    return dict(n=[a,b,width], m=len(good),
                **{name:[[encode(v) for v in row[t]] for row in good]
                   for t,name in enumerate("uvw")})


if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for name in ("a","b","k"):
        p.add_argument(name,type=int)
    p.add_argument("out",type=Path)
    p.add_argument("--frames",type=Path)
    p.add_argument("--S",nargs="*",type=int,default=[0])
    p.add_argument("--T",nargs="*",type=int,default=[0])
    p.add_argument("--pivot",type=int,default=-1)
    args=p.parse_args()
    frames=json.loads(args.frames.read_bytes()) if args.frames else (None,None)
    tab=build(args.a,args.b,args.k,args.S,args.T,frames,args.pivot)
    raw=json.dumps(tab,separators=(',',':')).encode()
    args.out.write_bytes(gzip.compress(raw,mtime=0) if args.out.suffix=='.gz' else raw)
    print(tab['n'], tab['m'])

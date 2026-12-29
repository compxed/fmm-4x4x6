"""Optional randomized ranking of cube projections, followed by exact certificates.
The saved JSON witnesses and the verifier work without NumPy.
"""
from rebuild import g, it, math, F, dot, read_json, det56, cube_extra
import numpy as np

Q=g.Q3


def candidates(xor=True):
    for ds in it.product(it.combinations(range(4),2),repeat=3):
        if xor and len({a^b for a,b in ds})!=1:continue
        def line(i,j):
            x,y=[Q[k] for k in range(4) if k not in (i,j)]
            return g.primitive([x[(z+1)%3]*y[(z-1)%3]-x[(z-1)%3]*y[(z+1)%3] for z in range(3)])
        d=g.kron(*(line(*a) for a in ds))
        pairs=list(it.product(*ds))
        W=[g.kron(*(Q[x] for x in t)) for t in pairs]
        yield ds,d,[g.primitive([dot(d,b)*v-dot(d,a)*w for v,w in zip(a,b)]) for a,b in zip(W[:4],W[::-1])]


def slice_map():
    from structure import eye
    X=[[0,1,0,1,0,0],[0,2,-1,0,0,1]]
    dual=X+[eye(6)[i] for i in [0,3,4,5]]
    return np.array([[g.kron(*(dual[i][3*j:3*j+3] for i,j in zip(I,J))) for J in it.product(range(2),repeat=3)] for I in it.product(range(6),repeat=3) if sum(i<2 for i in I)>=2])


def find(D,count=500,seed=20):
    from node_grid import nullspace
    M=slice_map()
    B=np.array([d for _,d,_ in D])
    choices=[(x,y) for x,y in it.product(D[0][2],D[1][2]) if not B.dot(x).any() and not B.dot(y).any() and np.linalg.matrix_rank(np.hstack((M@x,M@y)))==16]
    if not choices:return None
    N=np.array([g.primitive(x) for x in nullspace(B.tolist(),27)])
    rng=np.random.default_rng(seed)
    best=None
    for _ in range(count//100):
        p=rng.integers(len(N),size=(100,5,4))
        s=rng.choice([-1,1],p.shape)
        s[:,:,3]*=rng.integers(2,size=(100,5))
        tail=(N[p]*s[:,:,:,None]).sum(2)
        T=np.concatenate([np.array(choices)[rng.integers(len(choices),size=100)],tail],axis=1)
        vals=np.abs(np.linalg.det((M.reshape(-1,27)@T.transpose(0,2,1)).reshape(100,56,56).astype(float)))
        for j in np.flatnonzero(vals>=.8):
            v=int(round(vals[j]));a=v
            while a%2==0:a//=2
            score=(a>1,a,v,T[j].astype(bool).sum())
            if best is None or score<best[0]:best=score,T[j].tolist()
    return best


def findsmall():
    x=list(candidates());best=None
    for i,j in [(0,3),(4,7),(0,1),(3,7),(7,23),(15,23),(5,23),(1,3),(6,7),(10,22),(0,4)]:
        res=find([x[i],x[j]],2500,seed=154+i)
        if res is None:continue
        score,T=res
        print(i,j,score,flush=True)
        if best is None or score<best[0]:best=score,T
    return best


def proposal(d,a,b,seed=58):
    M=slice_map()
    T=g.tetra_projection()[:d]
    rng=np.random.default_rng(seed)
    P=(M.reshape(-1,27)@np.array(T).T).reshape(56,-1)
    # use a nullspace basis by exact integer elimination
    free=set(range(56))
    rows={}
    for rr in P.T:
        r={i:int(v) for i,v in enumerate(rr) if v}
        while r:
            j=min(r)
            if j not in rows:
                rows[j]=r;free.discard(j);break
            x,y=r[j],rows[j][j]
            r={i:r.get(i,0)*y-rows[j].get(i,0)*x for i in r.keys()|rows[j].keys()}
            r={i:v for i,v in r.items() if v}
            if r:
                c=math.gcd(*r.values());r={i:v//c for i,v in r.items()}
    assert len(free)==a*b
    X=[]
    for f in sorted(free):
        x=[0]*56;x[f]=1
        for j,r in sorted(rows.items(),reverse=True):
            x[j]=-F(sum(c*x[k] for k,c in r.items()),r[j])
        X.append(g.primitive(x))
    H=(np.asarray(X)@M.reshape(56,-1)).reshape(-1,8,27)
    best=None
    for it0 in range(80):
        k=160
        S=rng.choice([1,-1,0,0,0],(k,a,8))
        V=rng.choice([1,-1]+[0]*10,(k,b,27))
        J=(S[:,None,:,:]@H[None,:,:,:]@V.transpose(0,2,1)[:,None,:,:]).reshape(k,a*b,a*b)
        dets=np.linalg.det(J.astype(float))
        for idx in np.flatnonzero(abs(dets)>.8):
            val=int(round(abs(dets[idx])));a0=val
            while a0%2==0:a0//=2
            score=(a0!=1,a0,val,int(np.count_nonzero(S[idx]))+int(np.count_nonzero(V[idx])))
            if not best or score<best[0]:best=score,S[idx].tolist(),V[idx].tolist()
        if best and best[0][1]==1 and best[0][2]<32:break
    print('found',d,best and best[0],flush=True)
    return best and dict(S=best[1],V=best[2],T=T)



if __name__=='__main__':
    print("NumPy",np.__version__)
    score,T=findsmall()
    print("Exact 56 by 56 determinant",det56(T),"same witness",T==read_json("choice.json"))
    for d,a,b in [(6,2,4),(5,4,4),(4,4,6)]:
        q=proposal(d,a,b)
        print("Columns",27-d,"same witness",q==read_json(f"rect{27-d}.json"))

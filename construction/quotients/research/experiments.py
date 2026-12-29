"""Optional replay of the finite searches for negative and near-miss cases."""
from rebuild import (g, it, span, choose, original, S1, I, recover, project, det, dot,
                     compression, cut, reduced, read_json, math, enc, sys, Path)
from tempfile import TemporaryDirectory
import verify
import json


def save(t,shape):
    with TemporaryDirectory() as d:
        t=enc.balanced(t)
        path=Path(d)/'test.txt'
        path.write_text(''.join(' '.join(map(str,g.flat(line)))+'\n' for line in t))
        spec=(*shape,len(t))
        verify.DENOMINATORS[spec]=math.lcm(*(x.denominator for line in t for row in line for x in row))
        count=verify.check(path,*spec)
        print('VERIFIED',shape,len(t),count,flush=True)


def test(t,n,d):
    B=compression(t,1,n);C=compression(t,2,n)
    S=sorted([(len(h),r,h) for r,h in B.items() if len(h)>=6],reverse=True)
    opt=[]
    for D in it.combinations(S,d):
        X=[r for _,r,_ in D]
        mask=set(sum([g[2] for g in D],[]))
        poss=[s for s in C if any(dot(x,s) for x in X)]
        for Y in it.combinations(poss,d):
            M=[[dot(x,y) for y in Y] for x in X]
            if not det(M):continue
            R=mask.union(*(C[y] for y in Y))
            opt.append((len(R),X,Y))
    print('tested',n,d,len(opt),flush=True)
    seen=set()
    best=len(t)
    for k,X,Y in sorted(opt,reverse=True)[:150]:
        if len(t)-k>best+3:break
        from node_grid import reduce_rows
        key=tuple(tuple(v) for v in reduce_rows(Y)[0])
        if key in seen:continue
        seen.add(key)
        tx=cut(t,X,Y,n)
        count=len(tx)
        if count<=best:
            try:tt=recover(3,8,n-d,g.standardized((u,w) for u,v,w in tx))
            except ValueError:continue
            if len(tt)<best:
                best=len(tt)
                print('min',k,count,best,flush=True)
                save(tt,(3,8,n-d))
        if len(seen)>=12:break


def tryit(n,nd,extras,kind,seed=41):
    d0=(n-1)**2//4
    dead=[(0,j) for j in range(nd)] if kind=='r' else [(j,j) for j in range(nd)]
    size=(n-1)**2-len(dead)
    assert size%4==extras
    groups=choose(n,d0+len(dead) - (len(dead)+3-((n-1)**2%4))//4,[[1,0,0,1]],extras,dead,seed)
    if extras:groups=groups[:-extras]+[tuple(x[0] for x in groups[-extras:])]
    d=len(groups)
    ncols=n*n-d
    t=project(original(n),n*n,[[i*n+j for i,j in group] for group in groups])
    a=recover(n,4,ncols,t,True)
    result=[(g.flat(g.transpose(g.matrix(u,4))),w,v) for u,v,w in a]
    score=[n,ncols,nd,kind,len(result)]
    print(score,flush=True)
    save(result,(4,n,ncols))


def solve_search(n,nd,seed,dead):
    d0=(n-1)**2//4
    rem=((n-1)**2-nd)%4
    d=(n-1)**2//4 + nd - (nd+3-((n-1)**2%4))//4
    blocks=choose(n,d,S1,rem,dead,seed)
    if rem:
        part=tuple(u[0] for u in blocks[-rem:])
        if not any(span(n,A,part) for A in it.combinations(I,rem)):return
        blocks=blocks[:-rem]+[part]
    ncols=n*n-len(blocks)
    t=project(original(n),n*n,[[i*n+j for i,j in group] for group in blocks])
    a=recover(n,4,ncols,t)
    result=[(g.flat(g.transpose(g.matrix(u,4))),w,v) for u,v,w in a]
    return result,blocks


def search(n,q,stop):
    r=(n-1)**2
    best=9999
    for i in range(70 if n<=6 else 15):
        seed=13+i//5
        a=i%5
        dead=[(a%(n-1),j) for j in range(q)]
        try:
            res=solve_search(n,q,seed,dead)
            if not res:continue
            t,blocks=res
            print('trial',n,q,seed,dead,len(t),flush=True)
            if len(t)<best:
                shape=(4,n,n*n-len(blocks))
                save(t,shape)
                best=len(t)
                if best==stop+1 and json.loads(json.dumps(blocks))!=read_json(f"{n}_{q}.json"):
                    raise RuntimeError('different winning groups')
                if best<=stop:break
        except ValueError as e: print('fail',seed,e,flush=True)



def cube():
    for name,fn in [('xor',lambda i,j,k:i^j^k),('cyclic',lambda i,j,k:(i+j+k)%4),('mixed',lambda i,j,k:((i+j)%4)^k)]:
        sub=reduced(g.tetra_base(fn)[0])
        t=enc.balanced(recover(3,8,20,sub,True))
        print(name,sum(len(group)>=8 for group in compression(t,1,20).values()),'large input classes')
        save(t,(3,8,20))
        if name=='xor':
            for d in (1,2,3):
                test(t,20,d)


def grid():
    for n in (5,6,7):
        for nd in (1,2,3,4):
            for kind in (['r'] if nd==1 else ['r','d']):
                try:
                    tryit(n,nd,((n-1)**2-nd)%4,kind)
                except (ValueError,AssertionError) as e:
                    print('not used',n,nd,kind,repr(e),flush=True)


def sweep():
    search(5,1,290)
    search(6,2,484)
    search(7,1,772)
    search(7,2,760)


if __name__=='__main__':
    tasks={'cube':cube,'grid':grid,'sweep':sweep}
    for cmd in sys.argv[1:] or tasks:
        tasks[cmd]()

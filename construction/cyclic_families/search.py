"""Repeat the interval search for four cyclic families. Requires Python 3.10+."""
import json
from pathlib import Path
from math import lcm


def search(a, b):
    stop = 2*lcm(a+1,b+1)
    best = [(a*b*n,dict(kind="naive")) for n in range(stop+1)]
    for x,y in [(a,b),(b,a)]:
        for k in range(x+1,stop+1,x+1):
            for ell in range((k+y)//(y+1)*(y+1),stop+y+1,y+1):
                n = k+ell
                count = a*b*n-(a-1)*(b-1)*k
                if n<=stop and count<best[n][0]:
                    best[n] = count,dict(kind="full",a=x,b=y,k=k,l=ell,
                                         P=list(range(k)),Q=list(range(ell)))
                # Finite search limits. They do not imply optimality.
                if (ell>k+y and k>stop//2+2) or (ell>k+2*y and k<stop//2-3):
                    break
                mat = [[0]*ell for _ in range(k)]
                for i in range(k):
                    gap = ell-k if i==k-1 else 0
                    for p in range(i+2,i+x+1):
                        for z in range(i+2+gap,i+y+1):
                            mat[p%k][z%ell] += 1
                for flip in range(2 if k!=ell else 1):
                    r,s = (ell,k) if flip else (k,ell)
                    matrix = list(zip(*mat)) if flip else mat
                    for start in range(1 if k==ell else r):
                        score = [0]*s
                        left = []
                        for m in range(1,min(r,stop-1)+1):
                            u = (start+m-1)%r
                            left.append(u)
                            for j,h in enumerate(matrix[u]):
                                score[j] += h
                            # Heuristic for the shortest intervals, preserving the original
                            # tie-breaking order of the stored masks.
                            if m<=3 and m+s<=stop and sum(score)<a*b*(m+s)-best[m+s][0]:
                                continue
                            gain = 0
                            # With the first mask fixed, the gain is linear in the second.
                            ids = sorted(range(s),key=lambda j:-score[j])
                            for count,v in enumerate(ids[:stop-m],1):
                                gain += score[v]
                                val = a*b*(m+count)-gain
                                if val<best[m+count][0]:
                                    p,q = (ids[:count],left) if flip else (left,ids[:count])
                                    best[m+count] = val,dict(kind='cut',a=x,b=y,k=k,l=ell,
                                                             P=sorted(p),Q=sorted(q))
    return best


if __name__=="__main__":
    plans = json.loads(Path(__file__).with_name("plans.json").read_bytes())
    for a,b in [(4,6),(4,7),(5,7),(5,8)]:
        found = search(a,b)
        for n,(cost,plan) in enumerate(found[1:],1):
            name = f'{a}x{b}x{n}_m{cost}_ZT.json.gz'
            if plans.get(name)!=plan:
                raise ValueError(f'Unexpected plan for {name}')
        print(a,b,'OK',len(found)-1)

"""Close upper bounds under compositions up to dimension 36. Python 3.10+."""
import math, itertools
def key(s): return tuple(map(int,s.split("x")))
def name(t): return 'x'.join(map(str,t))
def sorted3(t): return tuple(sorted(t))
def conv(table): return {key(q):v for q,v in table.items()}

N=36
shapes=sorted(itertools.combinations_with_replacement(range(1,N+1),3),key=math.prod)
index={t:i for i,t in enumerate(shapes)}
divisors={n:[i for i in range(1,n+1) if n%i==0] for n in range(1,N+1)}
rules=[]
for t in shapes:
    sums,products,supers=set(),set(),set()
    for i,d in enumerate(t):
        s=list(t)
        if d<N:
            s[i]=d+1
            supers.add(index[sorted3(s)])
        for k in range(1,d//2+1):
            s[i]=k
            a=index[sorted3(s)]
            s[i]=d-k
            b=index[sorted3(s)]
            sums.add((min(a,b),max(a,b)))
    for p in itertools.product(*(divisors[d] for d in t)):
        q=tuple(d//v for d,v in zip(t,p))
        if min(math.prod(p),math.prod(q))>1:
            a,b=index[sorted3(p)],index[sorted3(q)]
            products.add((min(a,b),max(a,b)))
    rules.append((sorted(sums),sorted(products),sorted(supers)))
def close(*inputs):
    # All sums and products use strictly smaller volumes. A downward
    # restriction can introduce further changes, hence iteration.
    v=[min([math.prod(t)]+[d.get(t,math.prod(t)) for d in inputs]) for t in shapes]
    why=[None]*len(v)
    while True:
        old=v.copy()
        for i,(add,mul,_) in enumerate(rules):
            for a,b in add:
                if v[a]+v[b]<v[i]:
                    v[i]=v[a]+v[b]
                    why[i]=('sum',a,b)
            for a,b in mul:
                if v[a]*v[b]<v[i]:
                    v[i]=v[a]*v[b]
                    why[i]=('product',a,b)
        for i in reversed(range(len(v))):
            for a in rules[i][2]:
                if v[a]<v[i]:
                    v[i]=v[a]
                    why[i]=('restrict',a)
        if old==v:
            break
    return dict(zip(shapes,v)), {shapes[i]:o[0]+' '+','.join(f'{name(shapes[j])}={v[j]}' for j in o[1:]) for i,o in enumerate(why) if o}

def diff(before,after):
    return {t:(before[t],after[t]) for t in shapes if before[t]>after[t]}
def report(d):
    return len(d),sum(old-new for old,new in d.values()),max(((old-new,t) for t,(old,new) in d.items()),default=None)

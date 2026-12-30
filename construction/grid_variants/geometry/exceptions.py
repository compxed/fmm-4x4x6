"""Find exactly where a 4x9 V or 3x9 W becomes rank one. Needs SymPy."""
from pathlib import Path
from itertools import combinations
from functools import reduce
from collections import defaultdict
import sympy as sp, json
from verify_family import prove
if not __debug__:
    raise SystemExit("Run without -O")
t=sp.Symbol('t')
a=json.loads(Path(__file__).with_name('family.json').read_bytes())
prove(a)
def poly(p):
    return sp.Poly.from_list(p[::-1],t,domain='QQ')
found=defaultdict(list)
den=poly(a['D'])
for h,n in zip('vw',(4,3)):
    fixed=[]
    for i,rs in enumerate(a[h]):
        pol=[poly(p) for p in rs]
        assert reduce(lambda x,y:x.gcd(y),pol).degree()==0
        degree=max(map(len,rs))-1
        minors=[]
        for j,k in combinations(range(n),2):
            for l,m in combinations(range(9),2):
                v=pol[j*9+l]*pol[k*9+m]-pol[j*9+m]*pol[k*9+l]
                if v:minors.append(v)
        if not minors:
            fixed.append(i);continue
        d=reduce(lambda x,y:x.gcd(y),minors)
        assert max(p.degree() for p in minors)<=2*degree
        if max(p.degree() for p in minors)<2*degree:
            found['infinity',h].append(i)
        for f,e in d.factor_list()[1]:
            if den.rem(f).is_zero:continue
            assert f.degree()==1
            r=-f.nth(0)/f.nth(1)
            found[str(r),h].append(i)
    print(h,'rank one for all regular t:',fixed)
print('extra rank-one rows:',dict(found))
assert dict(found)=={('-2','v'):[23,32,33,41,42,47],('1/4','v'):[1,4,6,13,24,30]}

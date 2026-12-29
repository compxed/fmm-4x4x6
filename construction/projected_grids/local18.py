"""Replace only the original twenty terms and edit exactly eight B forms."""
from fractions import Fraction as F
from geometry import (grid_input,grid_pairs,spaces,recover,flat,ROOT,require)
import sys
sys.path.insert(0,str(ROOT.parents[1]))
from verify import exact


def local():
    S,T = spaces(4)
    T[2] = [F(-2*x,3) for x in (2,4,3,5,4,1,-7,-3,3,-7,-3,-2,5,-3,-2,2)]
    T[3] = [F(-x,6) for x in (11,25,33,47,25,-11,-25,-3,33,-25,-3,-11,47,-3,-11,11)]
    t = recover(4,4,16,grid_pairs(4,projection=(S,T)))
    source = grid_input(4)
    changed = []
    def ratio(a,b):
        x = next(F(x,y) for x,y in zip(a,b,strict=True) if y)
        require(all(v==x*w for v,w in zip(a,b,strict=True)),'different pair')
        return x
    for i in [*range(160),180,181,182,183]:
        j = i if i<160 else i-2
        u,v,w = source[i]
        a,b,c = t[j]
        scale = ratio(a,u)*ratio(c,w)
        adjusted = [scale*x for x in b]
        t[j] = (u,adjusted,w)
        if adjusted!=v:
            changed.append(i+1)
    require(changed==[25,26,27,28,49,50,51,52],changed)
    print('Changed B forms only on these retained terms:',changed)
    return t


def check():
    from math import lcm
    path = ROOT/'research/4x4x16_182_local.txt'
    t = local()
    txt = ''.join(' '.join(map(str,flat(row)))+'\n' for row in t)
    require(txt==path.read_text(),'local coefficients differ')
    rows = []
    for line in path.read_text().splitlines():
        vals = list(map(F,line.split()))
        require(len(vals)==144,'width')
        rows.append([[ (i,x) for i,x in enumerate(g) if x] for g in
                     (vals[:16],vals[16:80],vals[80:])])
    require(len(rows)==182,'count')
    scales = [lcm(*(x.denominator for r in rows for i,x in r[j])) for j in range(3)]
    print(exact(rows,scales,4,4,16,False),'exact equations, common denominator',lcm(*scales))


if __name__=='__main__':
    check()

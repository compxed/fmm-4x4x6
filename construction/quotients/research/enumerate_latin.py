"""Enumerate all order-four Latin cubes up to relabeling the colours.
Measure alternating subcubes for the two selected dual restrictions."""
from itertools import product, permutations, combinations
from collections import Counter
import json
from pathlib import Path


def latin():
    words=list(permutations(range(4)))
    orth=lambda a,b: all(i!=j for i,j in zip(a,b))
    squares=[a+b+c+d for a,b,c,d in product(words,repeat=4)
             if all(orth(i,j) for i,j in combinations([a,b,c,d],2))]
    across=[set(j for j,b in enumerate(squares) if orth(a,b)) for a in squares]
    for i,a in enumerate(squares):
        if a[:4]!=(0,1,2,3):continue
        for j in sorted(across[i]):
            for k in sorted(across[i]&across[j]):
                for h in sorted(across[i]&across[j]&across[k]):
                    yield a+squares[j]+squares[k]+squares[h]


def sites():
    yield ((0,2),(0,2),(1,3))
    yield ((2,3),(2,3),(2,3))


def check():
    f=Counter()
    sample={}
    for cube in latin():
        q=[]
        for t in sites():
            colours=[cube[i*16+j*4+k] for i,j,k in product(*t)]
            cnt=sum(colours[i^1]==colours[i^2]==colours[i^4] for i in range(8))
            q.append(cnt)
        f[tuple(q)]+=1
        sample.setdefault(tuple(q),cube)
    print('Normalized cubes',sum(f.values()),'normalized by initial line 0123')
    print('Histogram',sorted(f.items()))
    print('Two full subcubes',f[(8,8)])
    path=Path(__file__).parent / 'colourings.json'
    expected=[dict(good=list(q),count=f[q],representative=list(sample[q])) for q in sorted(f)]
    if json.loads(path.read_bytes())!=expected:
        raise ValueError('census differs from colourings.json')


if __name__=='__main__':check()

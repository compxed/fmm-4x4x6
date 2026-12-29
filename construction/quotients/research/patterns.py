"""Enumerate all two-colour 2x2x2 subcubes in every normalized Latin cube."""
from itertools import product, combinations, permutations
from collections import Counter
import json
from pathlib import Path
from enumerate_latin import latin, sites


def check():
    subcubes = list(product(combinations(range(4), 2), repeat=3))
    layouts = [tuple(i*16+j*4+k for i,j,k in product(*s)) for s in subcubes]
    distribution = Counter()
    two = []
    maxima = set()
    selected = [subcubes.index(t) for t in sites()]
    for a in latin():
        hits = [h for h,t in enumerate(layouts) if len({a[j] for j in t})==2]
        distribution[len(hits)] += 1
        if len(hits)==24:
            maxima.add(a)
        if all(j in hits for j in selected):
            two.append(a)
    ref = tuple(i^j^k for i,j,k in product(range(4),repeat=3))
    high = max(distribution)
    print('Subcubes per cube',len(layouts),'histogram',sorted(distribution.items()))
    axes = [(0,)+s for s in permutations((1,2,3))]
    orbit = {tuple(p[i]^q[j]^k for i,j,k in product(range(4), repeat=3))
             for p,q in product(axes,repeat=2)}
    if high!=24 or maxima!=orbit or len(maxima)!=36:
        raise ValueError('unexpected maximizers')
    print('Maximal count',high,'attained by precisely the',len(orbit),'XOR relabellings')
    print('Both selected subcubes',len(two),'unique XOR',two==[ref])
    stored = json.loads((Path(__file__).parent / 'colourings.json').read_bytes())
    if sum(distribution.values())!=sum(h['count'] for h in stored) or two!=[ref]:
        raise ValueError('inconsistent census')


if __name__ == '__main__':
    check()

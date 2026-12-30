"""Reconstruct the five products from edge partitions. Python 3.10+, standard library."""
import argparse
from fractions import Fraction
import gzip
import hashlib
from itertools import combinations, product
import json
from math import comb
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / 'construction/quotients/research'))
import symmetric

geo = symmetric.geo
ng = symmetric.ng
INPUTS = {
    8: ('2x8x14-r167.json', '4861e23b2cf37d89ba5125d77785e537e94e18161ebf1fa5fc12cd92347e49e3'),
    9: ('3x4x9_80_sparse.txt', '65a2384beb661ac0affb5ce7992b588058713ee9c4bc31d761b5eb8e595b2808'),
}


class Grid(ng.Grid):
    def __init__(self, n):
        self.n = n
        self.labels = range(n+1)
        self.z = (0, 1, -1, 2, -2, 3, -3, 4, -4, 5)[:n+1]
        self.p = [ng.lagrange(x, self.z[3:5]) for x in self.z]
        self.q = [ng.lagrange(x, self.z[:n]) for x in self.z]
        self.probes = [i for i in range(n) if i != 3]
        self.theta = [self.sample(lambda s,t: (t-s)*t**e) for e in range(n-1)]
        self.inv = ng.inverse([[v[i] for v in self.theta] for i in self.probes])


def partition(n):
    if n == 8:
        # Indices into z. In each pair the two endpoint sums differ.
        groups = [
            [(4,6),(2,6)], [(0,6),(0,4)], [(2,4),(1,6)], [(0,2),(1,2)],
            [(1,4),(3,4)], [(3,6),(5,6)], [(0,1),(0,3)], [(2,3),(2,5)],
            [(4,5),(4,7)], [(6,7),(0,5)], [(1,3),(0,7)], [(2,7),(1,5)],
            [(1,7),(3,7)], [(3,5),(5,7)],
        ]
        z = Grid(n).z
        for g in groups:
            geo.require(len({z[i]+z[j] for i,j in g}) == 2, 'singular edge pair')
    elif n == 9:
        # A point (i,j) has number 3i+j. Only incidence uses F_3.
        groups = []
        for a,b in [(0,1),(1,0),(1,1),(1,2)]:
            for c in range(3):
                line = [3*i+j for i,j in product(range(3), repeat=2) if (a*i+b*j)%3 == c]
                groups.append(list(combinations(line, 2)))
    else:
        raise ValueError(n)
    edges = sorted(e for group in groups for e in group)
    geo.require(edges == list(combinations(range(n), 2)), 'wrong edge partition')
    return groups


def read_input(n):
    name, digest = INPUTS[n]
    raw = (HERE / 'inputs' / name).read_bytes()
    geo.require(hashlib.sha256(raw).hexdigest() == digest, 'input digest mismatch')
    if n == 8:
        data = json.loads(raw)
        geo.require(data['n'] == [2,8,14] and data['m'] == 167, 'wrong auxiliary shape')
        def dense(key, t, width):
            row = data[key + '_sparse'][str(t)]
            result = [0]*width
            for j, c in zip(row['i'], row['c'], strict=True):
                result[j] = c
            return result
        for t in range(167):
            w = geo.flat(geo.transpose(geo.matrix(dense('w', t, 28), 2)))
            yield dense('u', t, 16), dense('v', t, 112), w
    else:
        for line in raw.decode('ascii').splitlines():
            row = list(map(Fraction, line.split()))
            geo.require(len(row) == 75, 'wrong 3x4x9 term width')
            yield row[:12], row[12:48], row[48:]


def check_input(n, terms):
    """Expand the ordered product tensor of the small input directly."""
    a,b,c = (2,8,14) if n == 8 else (3,4,9)
    geo.require(len(terms) == (167 if n == 8 else 80), 'wrong input count')
    tensor = {}
    for term in terms:
        support = [[(i,x) for i,x in enumerate(row) if x] for row in term]
        geo.require(all(support), 'zero input form')
        for (i,x),(j,y),(k,z) in product(*support):
            key = i,j,k
            tensor[key] = tensor.get(key,0) + x*y*z
    for i,j,k in product(range(a), range(b), range(c)):
        key = i*b+j, j*c+k, i*c+k
        tensor[key] = tensor.get(key,0) - 1
    geo.require(not any(tensor.values()), 'input tensor mismatch')


def projected(n):
    groups = partition(n)
    T = [[int((i,j) in g or (j,i) in g) for i,j in product(range(n), repeat=2)]
         for g in groups]
    terms = list(read_input(n))
    check_input(n, terms)
    if n == 8:
        S = [[1,-1,-1,1],[1,0,0,-1]]
        # 2x8x14 -> 8x2x14
        matrices = ((geo.transpose(geo.matrix(u,8)), geo.matrix(v,14), T) for u,v,_ in terms)
    else:
        S = [[1,0,0,0],[0,1,1,0],[0,0,0,1]]
        # Three copies of 3x4x9 -> 9x3x4
        matrices = ((geo.transpose(geo.matrix(w,9)), geo.transpose(geo.matrix(v,9)), T[i:i+4])
                    for i in (0,4,8) for _,v,w in terms)
    return geo.standardized((geo.flat(geo.mul(u,S)), geo.flat(geo.mul(w,t)))
                            for u,w,t in matrices)


def rebuild(n):
    extra = projected(n)
    grid = Grid(n)
    nodes = list(grid.nodes())
    lines = list(grid.correct(nodes, list(grid.blocks())))
    mixed = list(grid.mixed(nodes + lines))
    skew = comb(n,3)
    geo.require(len(mixed) == n*comb(n,2)+skew, 'unexpected mixed part')
    common = geo.standardized((u,w) for u,_,w in nodes + lines + mixed[-skew:])
    geo.require(len(common) == 2*n*n*(n+1)+skew, 'unexpected grid size')
    terms = symmetric.base_terms(n, common + extra)
    yield n*n, terms
    if n == 8:
        for k in (1,2,3):
            yield 64-k, symmetric.restrict(terms,64,[63,54,45][:k])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--size', type=int, choices=(8,9), help='rebuild only this grid')
    parser.add_argument('--inputs', action='store_true', help='check the two inputs and projections only')
    args = parser.parse_args()
    for n in ([args.size] if args.size else (8,9)):
        if args.inputs:
            print(n, len(projected(n)), 'projected pairs')
            continue
        for c, terms in rebuild(n):
            r = 1944 if n == 9 else 1375-11*(64-c)
            geo.require(len(terms) == r, 'wrong product count')
            path = ROOT / 'schemes' / f'4x{n}x{c}_{r}.txt.gz'
            with gzip.open(path, 'rt', encoding='ascii') as f:
                for i,(term,line) in enumerate(zip(terms, f, strict=True),1):
                    row = ' '.join(str(t) for factor in term for t in factor)
                    geo.require(line == row+'\n', f'{path.name}, term {i}')
            print(path.name, 'reconstructed exactly', flush=True)


if __name__ == '__main__':
    main()

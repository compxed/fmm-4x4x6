"""Find 4-dimensional frames with 8 vectors by reducing modulo 3 first."""
from itertools import permutations, product
from math import prod
from collections import Counter
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent


def load(path):
    return json.loads(path.read_bytes())


def sign(s):
    return (-1)**sum(x > y for i, x in enumerate(s) for y in s[i+1:])


perm = [(s, sign(s)) for s in permutations(range(4))]


def minors(x):
    for i in range(8):
        for j in range(5):
            mat = [x[(i+h)%8] for h in range(5) if h != j]
            yield abs(sum(parity*prod(mat[i][s[i]] for i in range(4))
                          for s, parity in perm))


def search(rows):
    if len(rows) == 8:
        if all(d%3 for d in minors(rows)):
            yield rows
        return
    # In a basis of the four previous vectors, a candidate must have
    # all coordinates nonzero. Normalize its first coefficient modulo 3.
    for pattern in product((-1, 1), repeat=3):
        v = [((sum(t*z for t,z in zip((1,)+pattern,col))+1)%3)-1
             for col in zip(*rows[-4:])]
        yield from search(rows+[v])


def lifts(frame):
    pairs = [(r, t) for r in range(5,8) for t in range(4) if frame[r][t]]
    for factors in product((1,-2),repeat=len(pairs)):
        x = [r[:] for r in frame]
        for (r,t), f in zip(pairs,factors):
            x[r][t] *= f
        yield x


if __name__ == '__main__':
    initial = [[int(i==j) for j in range(4)] for i in range(4)]+[[1]*4]
    candidates = list(search(initial))
    print('Normalized solutions modulo 3:',len(candidates))
    target = load(HERE/'plans/4x7x15.json')['frames'][0]
    assert target == load(HERE/'plans/4x7x16.json')['frames'][0]
    good = []
    for frame in candidates:
        for x in lifts(frame):
            if all(t and not (t & (t-1)) for t in minors(x)):
                good.append(x)
    assert target in good
    print('Dyadic lifts in this search:',len(good))
    print('Determinants of selected frame:',dict(Counter(minors(target))))

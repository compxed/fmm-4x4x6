"""Reproduce the two optimized addition plans from the baseline schedules."""
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path
import argparse
import gzip
import itertools
import json
import random
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parents[1]))
from construction.six_pairs import sumy


def cost(d):
    return sumy.counts(d)[0]

def synth(stages, limit, seed, guard):
    """Collect equivalent sums and replace their recipes by local cost minimization."""
    rng = random.Random(seed)
    n = stages[0]['inputs']
    original = [1 << i * 3 for i in range(n)]
    recipes = defaultdict(set)
    outputs = []
    targets = set()
    source_groups = []

    def register(parts):
        """Identify a ternary vector up to sign by its balanced base-eight digits."""
        v = sum(parts)
        assert v
        if len(parts) > 1:
            recipes[abs(v)].add(tuple(sorted(parts if v > 0 else [-x for x in parts])))
        return v
    base_choices = {}
    for stage in stages:
        nodes = original[:]
        outputs = []
        for a, b, sgn in stage['shared']:
            nodes.append(register((nodes[a], nodes[b] * sgn)))
        for o in stage['output']:
            row = []
            for c, group in o:
                s = register([nodes[abs(i) - 1] * (1 if i > 0 else -1) for i in group])
                source_groups.append([nodes[abs(i) - 1] * (1 if i > 0 else -1) for i in group])
                row.append((c, s))
                targets.add(abs(s))
            outputs.append(row)
        for k, group in recipes.items():
            if k not in base_choices:
                base_choices[k] = min(group, key=lambda q: (len(q), q))
    original_choices = base_choices
    inputset = set(original)
    pairs = list(sorted(inputset | set(recipes)))
    # Bound the number of auxiliary subset sums considered in the search.
    for ls in source_groups[:700]:
        if len(ls) < 3:
            continue
        for m in range(2, min(len(ls), 7 if len(ls) <= 6 else 3)):
            for sub in itertools.combinations(ls, m):
                v = abs(register(sub))
                if v not in original_choices:
                    original_choices[v] = next(iter(recipes[v]))
    allset = inputset | set(recipes)
    assert targets <= allset

    def link(a, b, s):
        """An existing sum also gives two ways to recover its summands."""
        if s not in inputset:
            recipes[s].add((min(a, b), max(a, b)))
        if a not in inputset:
            recipes[a].add((-b, s))
        if b not in inputset:
            recipes[b].add((-a, s))
    # Remainders only filter candidates. Check membership again with exact integers.
    p = 1000000007
    buckets = {v % p for v in allset}
    fr = [v % p for v in pairs]
    for i, a in enumerate(pairs):
        for j in range(i):
            if (fr[i] + fr[j]) % p in buckets:
                b = pairs[j]
                if a + b in allset:
                    link(a, b, a + b)
            if (fr[i] - fr[j]) % p in buckets:
                b = pairs[j]
                if a - b in allset:
                    link(a - b, b, a)
    choices = original_choices.copy()
    base = sum((len(l) - 1 for l in outputs))

    def solve(choice):
        """Count additions in the part of the graph needed by the outputs."""
        todo = list(targets - inputset)
        active = set(todo)
        total = base
        while todo:
            node = todo.pop()
            total += len(choice[node]) - 1
            for v in choice[node]:
                x = abs(v)
                if x not in active and x not in inputset:
                    todo.append(x)
                    active.add(x)
        return (total, active)

    def realize(choice):
        """Write a topologically sorted list of binary additions and subtractions."""
        new = {'inputs': n, 'shared': [], 'output': []}
        loc = {x: i + 1 for i, x in enumerate(original)}

        def emit(x):
            if x < 0:
                return -emit(-x)
            if x in loc:
                return loc[x]
            ls = [emit(k) for k in sorted(choice[x], key=lambda k: dep[abs(k)])]
            ptr = ls[0]
            for j in ls[1:]:
                new['shared'].append([abs(ptr) - 1, abs(j) - 1, 1 if (ptr > 0) == (j > 0) else -1])
                ptr = (n + len(new['shared'])) * (1 if ptr > 0 else -1)
            loc[x] = ptr
            return ptr
        for o in outputs:
            new['output'].append([[c, [emit(k)]] for c, k in o])
        return new
    initial, active = solve(choices)
    counts = Counter(inputset)
    counts.update(targets)
    for x in active:
        counts.update((abs(a) for a in choices[x]))

    def add(x, change):
        """Update references and count the operations added or released."""
        counts[x] += change
        if change == 1 and counts[x] != 1:
            return 0
        if change == -1 and counts[x] != 0:
            return 0
        if x in inputset:
            raise AssertionError
        return len(choices[x]) - 1 + sum((add(abs(v), change) for v in choices[x]))
    parents = defaultdict(set)
    for x, ls in choices.items():
        for v in ls:
            parents[abs(v)].add(x)

    def descendants(u):
        """Using any of these nodes to define u would create a cycle."""
        block = {u}
        todo = [u]
        while todo:
            for v in parents[todo.pop()]:
                if v not in block:
                    block.add(v)
                    todo.append(v)
        return block

    def depths():
        depth = dict.fromkeys(original, 0)

        def do(v):
            if v not in depth:
                ls = sorted((do(abs(k)) for k in choices[v]))
                t = ls[0]
                for a in ls[1:]:
                    t = max(t, a) + 1
                depth[v] = t
            return depth[v]
        for v in choices:
            do(v)
        return depth
    best = initial
    bestmap = choices.copy()
    # Favor shorter dependency chains in the last seven passes.
    for rep in range(limit):
        depths0 = depths()
        late = rep >= limit - 7
        if rep == limit - 7:
            for x in choices:
                for v in choices[x]:
                    parents[abs(v)].discard(x)
            choices = bestmap.copy()
            counts = Counter(inputset)
            counts.update(targets)
            for x in solve(choices)[1]:
                counts.update((abs(v) for v in choices[x]))
            for x in choices:
                for v in choices[x]:
                    parents[abs(v)].add(x)
        batch = [q for q in choices if len(recipes[q]) > 1 and counts[q] > 0]
        rng.shuffle(batch)
        for x in batch:
            if counts[x] == 0:
                continue
            for y in choices[x]:
                add(abs(y), -1)
            block = descendants(x)
            vals = []
            for route in sorted(recipes[x]):
                if any((abs(k) in block for k in route)):
                    continue
                dep = max((depths0[abs(k)] for k in route)) + len(route) - 1
                if guard and dep > max(depths0[x], guard) and (choices[x] != route):
                    continue
                c = len(route) - 1 + sum((add(abs(v), 1) for v in route))
                for v in route:
                    add(abs(v), -1)
                vals.append((c, (dep if late else 0.12 * dep) + rng.random(), route))
            for v in choices[x]:
                parents[abs(v)].discard(x)
            choices[x] = min(vals)[2]
            for v in choices[x]:
                parents[abs(v)].add(x)
            depths0[x] = max((depths0[abs(v)] for v in choices[x])) + len(choices[x]) - 1
            for y in choices[x]:
                add(abs(y), 1)
        c, active = solve(choices)
        if c <= best:
            best = c
            bestmap = choices.copy()
    choices = bestmap
    dep = depths()
    new = realize(bestmap)
    assert cost(new) == best
    return new

def pack_sums(stage):
    """Split W by output and magnitude, then transpose the sign matrix."""
    n = stage['inputs']
    blocks = sumy.expand(stage)
    groups = []
    for row in blocks:
        groups.append([(str(v), [i for i, w in row.items() if abs(w) == v]) for v in sorted(set(map(abs, row.values())))])
    trans = [{} for _ in range(n)]
    count = 0
    for row, line in zip(blocks, groups):
        for v, ids in line:
            for i in ids:
                trans[i][count] = Fraction(1 if row[i] > 0 else -1)
            count += 1
    return (count, trans, groups)

def invert(plan, groups, n):
    """Propagate signed contributions backwards to implement W with its original scales."""
    t = plan['inputs']
    uses = [[] for i in range(t + len(plan['shared']))]
    for i, entry in enumerate(plan['output']):
        for factor, ids in entry:
            assert factor == '1'
            for j in ids:
                uses[abs(j) - 1].append((i + 1) * (1 if j > 0 else -1))
    ops = []
    depths = [0] * n

    def combine(ls):
        if not ls:
            return 0
        while len(ls) > 1:
            ls.sort(key=lambda i: depths[abs(i) - 1])
            i, j = (ls.pop(0), ls.pop(0))
            if j > 0 and i < 0:
                i, j = (j, i)
            ops.append([abs(i) - 1, abs(j) - 1, 1 if i * j > 0 else -1])
            depths.append(1 + max(depths[abs(i) - 1], depths[abs(j) - 1]))
            ls.append((n + len(ops)) * (1 if i > 0 else -1))
        return ls[0]
    for k in range(len(uses) - 1, t - 1, -1):
        a, b, sgn = plan['shared'][k - t]
        z = combine(uses[k])
        if z:
            uses[a].append(z)
            uses[b].append(z * sgn)
    out = []
    k = 0
    for g in groups:
        line = []
        for v, ids in g:
            tag = combine(uses[k])
            assert tag
            line.append([v, [tag]])
            k += 1
        out.append(line)
    x = {'inputs': n, 'shared': ops, 'output': out}
    return x


def replay(name):
    """Use the selected seeds to repeat only the winning searches."""
    directory = ROOT / name
    coeff = sumy.coefficients(name)
    original = json.loads(gzip.decompress((directory / "sums.json.gz").read_bytes()))
    data = sumy.expressions(coeff)[:2]
    n, rows, scales = pack_sums(original[2])
    data.append((n, rows))
    # Each entry records the winning search family and the tie-breaking seed.
    selected = {
        'shared': [('wide', 31), ('pool', 10), ('wide', 309)],
        'direct': [('wide', 400), ('wide', 400), ('pool', 10)],
    }
    result = []
    for h, (kind, seed) in enumerate(selected[name]):
        if kind == 'wide':
            seeds = [2, 504, 29, 6, 16, 211, 77, 123, 12, 82, 35, 18, 430]
            rounds = 50
        else:
            seeds = [504, 6, 211, 29]
            rounds = 28
        if h < 2:
            seeds.append(-1)
        random.Random(seed).shuffle(seeds)
        if kind == 'wide':
            seeds = seeds[:(6, 10, 14)[seed % 3]]
        candidates = [original[h] if i == -1 else sumy.build(*data[h], i) for i in seeds]
        if kind == 'wide':
            guard = (8, 0, 9)[seed % 3]
        else:
            guard = (7, 0, 8)[seed % 3]
        out = synth(candidates, rounds, seed, guard)
        if h == 2:
            out = invert(out, scales, original[2]['inputs'])
        if sumy.expand(out) != sumy.expand(original[h]):
            raise ValueError(f'Bad stage {h}')
        result.append(out)
    reported = json.loads(gzip.decompress((directory / "sums-fast.json.gz").read_bytes()))
    if result != reported:
        raise ValueError(f'Plan differs for {name}')
    print(name, list(map(cost, result)), sumy.verify(coeff, result), "OK")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("variant", choices=("shared", "direct", "both"), nargs="?", default="both")
    variant = args.parse_args().variant
    for name in (["shared", "direct"] if variant == "both" else [variant]):
        replay(name)

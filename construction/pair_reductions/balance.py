"""Distribute the scalar of a primitive tensor among its three factors."""
from bisect import bisect_right
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from math import ceil, gcd, isqrt, lcm, prod

from construction.grid_variants.rebuild import Q, cube_multiple, primitive


@lru_cache(None)
def divisors(n):
    values = [1]
    prime = 2
    while prime * prime <= n:
        if n % prime == 0:
            previous = values.copy()
            power = 1
            while n % prime == 0:
                n //= prime
                power *= prime
                values.extend(v * power for v in previous)
        prime = 3 if prime == 2 else prime + 2
    if n > 1:
        values += [v * n for v in values]
    return sorted(values)


@lru_cache(120000)
def choose(weight, limit, profiles, old):
    """Minimize the denominator first, then balance sizes and retain unit entries."""
    # Extra factors of 2 and 3 allow small redistributions without using
    # every prime of the global denominator for every term.
    d = gcd(limit, weight.denominator * 24)
    total = weight * d**3
    assert total.denominator == 1
    height = [row[-1][0] for row in profiles]
    units = [{d // x: count for x, count in row if d % x == 0} for row in profiles]
    # Penalize growth beyond the old peak, capped at 520 for large outliers.
    target = max(2, min(520, ceil(max(h * s for h, s in zip(height, old)))))
    best = None
    for a in divisors(total.numerator):
        rem = total.numerator // a
        if best and (a * height[0] > best[0] or rem * height[1] * height[2] > best[0]**2):
            continue
        choices = divisors(rem)
        # Try both sides of the balance point for V and W, plus every
        # divisor that makes at least one entry of either factor a unit.
        j = bisect_right(choices, isqrt(rem * height[2] // height[1]))
        candidates = choices[max(0, j - 1):j + 1]
        candidates.extend(b for b in units[1] if rem % b == 0)
        candidates.extend(rem // c for c in units[2] if rem % c == 0)
        for b in candidates:
            triple = a, b, rem // b
            peak = max(x * h for x, h in zip(triple, height))
            ones = sum(row.get(x, 0) for row, x in zip(units, triple))
            score = max(target * d, peak), -ones, peak, triple
            if best is None or score < best:
                best = score
    trial = tuple(Fraction(x, d) for x in best[-1])

    def cost(triple):
        peak = max(h * s for h, s in zip(height, triple))
        ones = sum(n for row, s in zip(profiles, triple) for x, n in row if x * s == 1)
        return max(target, peak), -ones, peak

    if all(limit % x.denominator == 0 for x in old) and cost(old) <= cost(trial):
        return old
    return trial


def balance(terms):
    work = []
    common = 1
    for term in terms:
        rows, old = zip(*(primitive(row) for row in term))
        weight = prod(old)
        common = lcm(common, weight.denominator)
        work.append((rows, old, weight))
    limit = cube_multiple(common)
    result = []
    for rows, old, weight in work:
        profiles = tuple(tuple(sorted(Counter(map(abs, row.values())).items())) for row in rows)
        scales = choose(weight, limit, profiles, old)
        assert prod(scales) == weight
        result.append(tuple({i: Q(v * s) for i, v in row.items()} for row, s in zip(rows, scales)))
    return result

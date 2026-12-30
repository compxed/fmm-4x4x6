"""Factor the weight of each primitive tensor at a specified common denominator."""
from bisect import bisect_right
from collections import Counter
from functools import lru_cache
from math import isqrt, lcm, prod

from construction.grid_variants.rebuild import coeff, cube_multiple, primitive
from construction.pair_reductions.balance import divisors


@lru_cache(None)
def choose(n, d, profiles):
    peaks = [hist[-1][0] for hist in profiles]
    unit = [{d // x: count for x, count in hist if d % x == 0} for hist in profiles]

    def cost(a, b, c):
        peak = max(a * peaks[0], b * peaks[1], c * peaks[2])
        ones = unit[0].get(a, 0) + unit[1].get(b, 0) + unit[2].get(c, 0)
        return max(2 * d, peak), -ones, peak, (a, b, c)

    # For small weights enumerate all ties in lexicographic order.
    if n < 100_000:
        return min(cost(a, b, n // a // b) for a in divisors(n) for b in divisors(n // a))[-1]

    best = None
    for a in divisors(n):
        rem = n // a
        if best and (a * peaks[0] > best[0] or rem * peaks[1] * peaks[2] > best[0]**2):
            continue
        choices = divisors(rem)
        # For a fixed first scale, check the two divisors around the balance
        # point and every divisor that can make either remaining factor a unit.
        j = bisect_right(choices, isqrt(rem * peaks[2] // peaks[1]))
        candidates = choices[max(0, j-1):j+1]
        candidates += [b for b in unit[1] if rem % b == 0]
        candidates += [rem // c for c in unit[2] if rem % c == 0]
        for b in candidates:
            trial = cost(a, b, rem // b)
            if best is None or trial < best:
                best = trial
    return best[-1]


def balance(terms, denominator, *, minimum=True):
    result = []
    common = 1
    for term in terms:
        rows, factors = zip(*(primitive(row) for row in term))
        weight = prod(factors)
        common = lcm(common, weight.denominator)
        n = weight * denominator**3
        assert n.denominator == 1 and n > 0
        profiles = tuple(tuple(sorted(Counter(map(abs, row.values())).items())) for row in rows)
        multipliers = choose(int(n), denominator, profiles)
        assert prod(multipliers) == n
        result.append(tuple({i: coeff(x, v, denominator) for i, x in row.items()}
                            for row, v in zip(rows, multipliers)))
    if minimum:
        assert denominator == cube_multiple(common)
    return result

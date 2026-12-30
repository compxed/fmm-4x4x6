"""Independently expand both schedules for each 615-product decomposition."""
from collections import Counter
from fractions import Fraction
import gzip
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(REPO))
from verify import parse


def expand(stage, incoming, costs):
    """Propagate exact forms and addition depths in evaluation order."""
    depth = list(incoming)
    assert len(depth) == stage["inputs"]
    nodes = [{i: 1} for i in range(len(depth))]

    def accumulate(buf, idx, weight):
        assert 0 <= idx < len(nodes)
        for k, v in nodes[idx].items():
            buf[k] += v * weight
            if not buf[k]:
                del buf[k]

    for a, b, sign in stage["shared"]:
        assert sign in (-1, 1)
        buf = Counter()
        accumulate(buf, a, 1)
        accumulate(buf, b, sign)
        nodes.append(buf)
        depth.append(1 + max(depth[a], depth[b]))

    costs["adds"] += len(stage["shared"])
    rows, depths = [], []
    for row in stage["output"]:
        buf = Counter()
        longest = None
        assert row
        for factor, group in row:
            assert group and factor in ("1", "1/2", "1/8")
            costs[factor] += 1
            weight = Fraction(factor)
            d = None
            for tag in group:
                assert tag
                index = abs(tag) - 1
                accumulate(buf, index, weight if tag > 0 else -weight)
                d = depth[index] if d is None else 1 + max(d, depth[index])
            longest = d if longest is None else 1 + max(d, longest)
        costs["adds"] += sum(len(group) for _, group in row) - 1
        rows.append(dict(buf))
        depths.append(longest)
    return rows, depths


def check(terms, plan):
    assert len(plan) == 3
    costs = Counter()
    u, left = expand(plan[0], [0] * 77, costs)
    v, right = expand(plan[1], [0] * 132, costs)
    assert len(u) == len(v) == len(terms) == 615
    w, out = expand(plan[2], map(max, left, right), costs)
    assert len(w) == 84

    # Uniform input factors may have moved into W. Compare each product
    # up to these two scalars, converting MMC output indices to row order.
    for i, (a, b, c) in enumerate(terms):
        scale = Fraction(1)
        for src, dst in ((a, u[i]), (b, v[i])):
            k, val = src[0]
            ratio = dst[k] / val
            assert ratio and {j: ratio * x for j, x in src} == dst
            scale *= ratio
        expected = {k % 7 * 12 + k // 7: x / scale for k, x in c}
        assert expected == {j: row[i] for j, row in enumerate(w) if i in row}
    return costs["adds"], costs["1/2"], costs["1/8"], max(out)


def main():
    expected = {
        "shared": [(3589, 100, 18, 22), (3213, 100, 18, 20)],
        "direct": [(3728, 106, 36, 27), (3209, 106, 36, 20)],
    }
    for name, targets in expected.items():
        folder = REPO / "schemes" / ("" if name == "shared" else "direct")
        terms, _ = parse(folder / "7x11x12_m615_Q.json.gz", 7, 11, 12, 615)
        for file, target in zip(("sums.json.gz", "sums-fast.json.gz"), targets):
            plan = json.loads(gzip.decompress((HERE / name / file).read_bytes()))
            result = check(terms, plan)
            assert result == target, result
            adds, halves, eighths, depth = result
            print(name, file, "OK", adds, "additions", halves, "halves",
                  eighths, "eighths", depth, "depth")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    main()

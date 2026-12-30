"""Test coordinate changes on 24 projections and 14 paired directions."""
import argparse
import csv
import sys

from rebuild import (PLANS, TRANSFORMS, artifact, cutonce, perform, shape,
                     squeeze)
from verify import exact


def restrict(parent, steps, mode):
    terms = artifact("base" if mode == "full" else "raw", parent)
    if mode == "basis":
        perform(terms, [op for op in TRANSFORMS[parent]["ops"] if op[0] != "f"])
    terms = squeeze(terms)
    for axis, e, f in steps:
        terms = squeeze(cutonce(terms, axis, e, f))
    return len(terms), sum(len(row) for term in terms for row in term)


def survey():
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["format", "parent", "raw_count", "raw_nonzeros",
                     "basis_count", "basis_nonzeros", "full_count", "full_nonzeros"])
    for name in sorted(PLANS, key=shape):
        plan = PLANS[name]["plan"]
        if plan[0] != "p":
            continue
        params = plan[1]
        parent = params["name"]
        data = [restrict(parent, params["steps"], mode)
                for mode in ("raw", "basis", "full")]
        assert data[-1][0] == PLANS[name]["cost"]
        writer.writerow([name, parent, *data[0], *data[1], *data[2]])
        sys.stdout.flush()


def pairs():
    terms = artifact("raw", "13x13x28")
    assert len(terms) == 2716
    for i in range(14):
        e = [int(j == i) for j in range(28)]
        f = [int(j in (i, i + 14)) for j in range(28)]
        cut = cutonce(terms, 2, e, f)
        reduced = squeeze(cut)
        assert len(cut) == 2714 and len(reduced) == 2691
        assert all(abs(q) == 1 for t in reduced for row in t for q in row.values())
        # Flatten all three matrices by rows for the independent integer check.
        packed = [[[(a * width + b, v) for (a, b), v in row.items()]
                   for row, width in zip(term, (13, 27, 27))] for term in reduced]
        count = exact(packed, (1, 1, 1), 13, 13, 27, False)
        print(i, i + 14, len(terms), len(cut), len(reduced), count, "OK", flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pairs", action="store_true", help="check the 14 paired directions")
    if parser.parse_args().pairs:
        pairs()
    else:
        survey()

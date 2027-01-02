"""Audit the outer and inner input tensors independently with construction/frames/exact.cpp."""

import math
import sys
from pathlib import Path

import proof
from rebuild import archive, verify

if __name__ == "__main__":
    exe = Path(sys.argv[1])
    for part in ("inner", "outer"):
        total = eq = 0
        for raw in archive()[part].values():
            terms = proof.load(raw)
            d = raw["d"]
            verify(proof.dense(d, terms), "x".join(map(str, d)), len(terms), exe)
            total += 1
            eq += math.prod(d) ** 2
        print(part, total, eq)

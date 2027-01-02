"""Compare addition schedules on a fixed sample of 8,192 pairs. Requires NumPy."""
import csv
import gzip
import json
from pathlib import Path
import sys

import numpy as np


def apply(program, side, inputs):
    """Sum +1 terms, subtract -1 terms, then add all remaining weighted terms."""
    slots = list(inputs)

    def evaluate(row):
        positive, negative, weighted = [], [], []
        for term in row:
            x = slots[term["index"]]
            weight = term["value"]
            if weight == 1:
                positive.append(x)
            elif weight == -1:
                negative.append(x)
            else:
                weighted.append(np.float32(weight) * x)
        if positive:
            result = positive[0]
            for x in positive[1:]:
                result = result + x
            for x in negative:
                result = result - x
        elif negative:
            result = negative[0]
            for x in negative[1:]:
                result = result + x
            result = -result
        else:
            result = weighted.pop(0)
        for x in weighted:
            result = result + x
        return result

    for row in program[side + "_fresh"]:
        slots.append(evaluate(row))
    return np.stack([evaluate(row) for row in program[side]])


def main():
    directory = Path(__file__).resolve().parent
    programs = {}
    for path in sorted(directory.glob("12x12x12_*_reduced.json.gz")):
        with gzip.open(path) as f:
            p = json.load(f)
        programs[p["complexity"]["reduced"]] = p
    rng = np.random.default_rng(6001527)
    errors = {count: [] for count in programs}
    for _ in range(16):
        a, b = rng.standard_normal((2, 512, 12, 12)).astype(np.float32)
        reference = a.astype(np.float64) @ b.astype(np.float64)
        norm = np.linalg.norm(reference, axis=(1, 2))
        for count, p in programs.items():
            u = apply(p, "u", a.reshape(512, -1).T)
            v = apply(p, "v", b.reshape(512, -1).T)
            result = apply(p, "w", u * v).T.reshape(-1, 12, 12).transpose(0, 2, 1)
            if result.dtype != np.float32:
                raise ValueError("Unexpected promotion")
            errors[count].extend(np.linalg.norm(result - reference, axis=(1, 2)) / norm)

    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["additions", "pairs", "median", "p95", "maximum", "smaller_error_than_4877"])
    for count, values in sorted(errors.items()):
        x = np.array(values)
        writer.writerow([count, len(x), np.median(x), np.quantile(x, .95), x.max(),
                         np.count_nonzero(x < errors[4877])])


if __name__ == "__main__":
    main()

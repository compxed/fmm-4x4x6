"""Reproduce the FP32 comparisons on CPU using NumPy. No other dependency."""
import csv
import gzip
import json
import os
from fractions import Fraction
from pathlib import Path

for variable in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[variable] = "1"

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def read_graph(path):
    with gzip.open(ROOT / path, "rt") as source:
        graphs = json.load(source)
    return [(size, [[(i, np.float32(Fraction(c))) for i, c in expr]
                    for expr in steps + outputs], len(outputs)) for size, steps, outputs in graphs]


def evaluate(graph, inputs):
    size, exprs, count = graph
    if len(inputs) != size:
        raise ValueError("unexpected block count")
    nodes = list(inputs)
    for expr in exprs:
        total = None
        for i, c in expr:
            value = c * nodes[i]
            total = value if total is None else total + value
        nodes.append(total)
    return np.stack(nodes[-count:])


def multiply(graphs, a, b, block=64):
    def split(t):
        m, n = t.shape
        grid = t.reshape(m//block, block, n//block, block)
        return grid.transpose(0, 2, 1, 3).reshape(-1, block, block)

    left, right, output = graphs
    x = evaluate(left, split(a))
    y = evaluate(right, split(b))
    result = evaluate(output, x @ y)
    m, n = a.shape[0], b.shape[1]
    return result.reshape(m//block, n//block, block, block).transpose(0, 2, 1, 3).reshape(m, n)


def compare(n, rows, block=64):
    rng = np.random.default_rng(5911600 + n)
    programs = {r["variant"]: read_graph(r["graph"]) for r in rows if r["format"] == f"3x5x{n}"}
    error = dict.fromkeys(["classical", *programs], 0.)
    energy = 0.
    for _ in range(8):
        a = rng.standard_normal((3*block, 5*block)).astype(np.float32)
        b = rng.standard_normal((5*block, n*block)).astype(np.float32)
        ref = a.astype(float) @ b.astype(float)
        energy += np.sum(ref**2)
        error["classical"] += np.sum((a @ b - ref)**2)
        for label, graphs in programs.items():
            error[label] += np.sum((multiply(graphs, a, b, block) - ref)**2)
    for label, value in error.items():
        print(f"3x5x{n} {label} {np.sqrt(value/energy):.9g}")


if __name__ == "__main__":
    with (HERE / "variants.csv").open() as source:
        rows = list(csv.DictReader(source))
    for width in (17, 21, 23):
        compare(width, rows)

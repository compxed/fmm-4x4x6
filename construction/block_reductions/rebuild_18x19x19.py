"""Reproduce the restricted odd LITA scheme from upstream scripts/lita_odd.py."""
import argparse
from collections import defaultdict
from fractions import Fraction
import gzip
import hashlib
import importlib.util
import json
from pathlib import Path

SOURCE_SHA256 = "db9eb2e82c5a7583258565d2868b0591522892da74999b310af4ae9f56cfc944"
PIVOTS = [3275, 1999, 2431, 2539, 2311, 2587, 2590, 2611, 2167, 2563]
Y = [1]*9 + [-7] + [1]*9


def restrict(terms):
    # Restrict the first matrix by y^T A = 0. For the third factor in
    # tr(ABC), use C = [0 | C'] + z y^T and store z at negative indices.
    for term in terms:
        restricted = []
        for axis, (row, den) in enumerate(term):
            new = defaultdict(int)
            for t, val in row.items():
                i, j = divmod(t, 19)
                if axis == 0:
                    if i:
                        new[(i-1)*19+j] += val
                    else:
                        for k in range(1, 19):
                            new[(k-1)*19+j] -= val*Y[k]
                elif axis == 1:
                    new[t] += val
                else:
                    if j:
                        new[i*18+j-1] += val
                    new[-1-i] += val*Y[j]
            nonzero = {k: Fraction(x, den) for k, x in new.items() if x}
            if not nonzero:
                break
            restricted.append(nonzero)
        if len(restricted) == 3:
            yield restricted


def eliminate(terms):
    # Substitute one free coordinate of z at a time. The trace is
    # independent of z on the restricted input space.
    for index in PIVOTS:
        pivot = terms[index][2].copy()
        column = min(pivot)
        if column >= 0:
            raise ValueError("invalid auxiliary coordinate")
        for _, _, w in terms:
            if column not in w:
                continue
            ratio = w[column]/pivot[column]
            for k, x in pivot.items():
                w[k] = w.get(k, 0) - ratio*x
                if not w[k]:
                    del w[k]
    result = [t for t in terms if t[2]]
    if any(min(t[2]) < 0 for t in result) or len(result) != 3416:
        raise ValueError("unexpected residual terms")
    return result


def dense(row, size):
    out = [0]*size
    for i, x in row.items():
        out[i] = int(x) if x.denominator == 1 else str(x)
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path, help='upstream lita_odd.py')
    parser.add_argument('--output', type=Path, help='optional uncompressed JSON')
    args = parser.parse_args()
    if hashlib.sha256(args.source.read_bytes()).hexdigest() != SOURCE_SHA256:
        raise ValueError("Expected scripts/lita_odd.py from khoruzhii/lita at 1486ce4")
    spec = importlib.util.spec_from_file_location('lita_odd', args.source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    rows = list(restrict(module.iter_terms(19)))
    if len(rows) != 3453:
        raise ValueError("unexpected restriction size")
    result = eliminate(rows)
    data = dict(n=[18,19,19], m=len(result))
    for j, (name, width) in enumerate(zip('uvw', (342,361,342))):
        data[name] = [dense(term[j], width) for term in result]
    raw = (json.dumps(data, separators=(',', ':'))+'\n').encode()
    file = Path(__file__).resolve().parents[2]/'schemes'/'18x19x19_m3416_Q.json.gz'
    if raw != gzip.decompress(file.read_bytes()):
        raise ValueError("reconstruction differs from the certificate")
    if args.output:
        args.output.write_bytes(raw)
    print("OK 18x19x19 3416", hashlib.sha256(raw).hexdigest())


if __name__ == '__main__':
    main()

"""Compare the two submitted inputs with Putumbaka's published canonical hashes.

An optional provenance check on the original ZIP. The catalogue builds its own
versions from small seeds and never needs the ZIP to rebuild or verify results.
"""
import argparse
from fractions import Fraction
import gzip
import hashlib
import json
from pathlib import Path
import sys
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from construction.grid_variants.rebuild import primitive

# Uncompressed JSON hashes in the Q rows of rebuild.csv at 33570900be70.
EXPECTED = {
    "8x11x14": "fae7188d53797da51baa1a31eefbcc2bbd34a9e17c84a37c39db4ef23d75d72e",
    "8x12x15": "99375b5b6c44c8b7ee1bc91a62df50e636da009fdaedebf26302d69c16e7934d",
}


def canonical_hash(scheme):
    def compact(row):
        return json.dumps(row, separators=(",", ":"))

    rows = {k: [] for k in "uvw"}
    for u, v, w in zip(scheme["u"], scheme["v"], scheme["w"], strict=True):
        scale = Fraction(1)
        for k, row in (("v", v), ("w", w)):
            base, factor = primitive({i: Fraction(x) for i, x in enumerate(row) if x})
            sign = 1 if base[min(base)] > 0 else -1
            rows[k].append(compact([sign * base.get(i, 0) for i in range(len(row))]))
            scale *= factor * sign
        values = [Fraction(x) * scale for x in u]
        rows["u"].append(compact([int(x) if x.denominator == 1 else str(x) for x in values]))
    # Match the exact layout of tools/mmlib.py in the cited table.
    text = '{"n":' + compact(scheme["n"]) + ',"m":' + str(scheme["m"]) + ',"z2":false'
    for k in "uvw":
        text += ',\n"' + k + '":[\n' + ',\n'.join(rows[k]) + '\n]'
    return hashlib.sha256((text + '}\n').encode("ascii")).hexdigest()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    args = parser.parse_args()
    with zipfile.ZipFile(args.archive) as source:
        for name, expected in EXPECTED.items():
            raw = source.read(f"interpolacja-pary/wejscia/{name}.json.gz")
            actual = canonical_hash(json.loads(gzip.decompress(raw)))
            if actual != expected:
                raise ValueError(f"Different scheme for {name}")
            print(name, actual)

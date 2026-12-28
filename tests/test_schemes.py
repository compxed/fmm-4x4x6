"""Regression tests. Run with python3 -m unittest discover -s tests."""
from fractions import Fraction
from math import lcm
import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import verify


class VerifierTests(unittest.TestCase):
    def setUp(self):
        self.temp = TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / "4x4x6_72.txt"
        self.rows = (verify.ROOT / "schemes" / self.path.name).read_text().splitlines()

    def reject(self, pattern):
        self.path.write_text("\n".join(self.rows) + "\n", encoding="ascii")
        with self.assertRaisesRegex(ValueError, pattern):
            verify.check(self.path, 4, 4, 6, 72)

    def test_change_one_sign(self):
        row = self.rows[0].split()
        i = next(i for i, t in enumerate(row) if t != "0")
        row[i] = str(-Fraction(row[i]))
        self.rows[0] = " ".join(row)
        self.reject("Brent residual")

    def test_truncated(self):
        self.rows.pop()
        self.reject("expected 72 terms")

    def test_extra_value(self):
        self.rows[0] += " 0"
        self.reject("expected 64 values")

    def test_invalid_coefficient(self):
        for invalid in ("0.1", "1/0", "nan", "1/03"):
            with self.subTest(token=invalid), self.assertRaises(ValueError):
                verify.coefficient(invalid)

    def test_all_bounds(self):
        for name in (verify.filename, verify.mmc_filename):
            total = 0
            for spec in verify.BOUNDS:
                file = verify.ROOT / "schemes" / name(*spec)
                total += verify.check(file, *spec)
            self.assertEqual(total, 9608407)


class MMCTests(unittest.TestCase):
    def test_index_and_coefficients(self):
        index = json.loads((verify.ROOT / "matmulcatalog-index.json").read_bytes())
        self.assertEqual(index["spec"], "matmulcatalog-index/1")
        self.assertEqual(index["layout"], "dense-rows")
        self.assertEqual(index["c_order"], "column-major")
        self.assertTrue(index["citation"] and index["licence"])
        specs = [(*s["format"], s["rank"]) for s in index["schemes"]]
        self.assertCountEqual(specs, verify.BOUNDS)
        for entry, spec in zip(index["schemes"], specs):
            m, k, n, rank = spec
            self.assertEqual(entry["class"], "Q")
            self.assertEqual(entry["path"], "schemes/" + verify.mmc_filename(*spec))
            raw = (verify.ROOT / entry["path"]).read_bytes()
            self.assertEqual(hashlib.sha256(raw).hexdigest(), entry["sha256"])
            data = json.loads(raw)
            path = verify.ROOT / "schemes" / verify.filename(*spec)
            rows = path.read_text().splitlines()
            self.assertEqual(len(rows), rank)
            for r, line in enumerate(rows):
                u, v, w = (data[key][r] for key in ("u", "v", "w"))
                output = [w[j*m+i] for i in range(m) for j in range(n)]
                self.assertEqual(list(map(str, u + v + output)), line.split())

    def setUp(self):
        self.temp = TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / "4x4x6_m72_Q.json"
        self.data = json.loads((verify.ROOT / "schemes" / self.path.name).read_bytes())

    def reject(self, pattern):
        self.path.write_text(json.dumps(self.data), encoding="ascii")
        with self.assertRaisesRegex(ValueError, pattern):
            verify.check(self.path, 4, 4, 6, 72)

    def test_row_major_output(self):
        self.data["w"] = [[r[4*j+i] for i in range(4) for j in range(6)]
                          for r in self.data["w"]]
        self.reject("Brent residual")

    def test_bad_rank(self):
        self.data["m"] = 71
        self.reject("dimensions or rank")

    def test_bad_row_length(self):
        self.data["v"][0].pop()
        self.reject("expected 24 entries")

    def test_nonexact_values(self):
        for x in (True, 1.0, None, "1/3"):
            with self.subTest(value=x):
                self.data["u"][0][0] = x
                self.reject("expected integer|common denominator")


class InterpolationTests(unittest.TestCase):
    def test_maple_order_and_equations(self):
        total = 0
        for spec in verify.INTERPOLATION:
            m, k, n, rank = spec
            maple = verify.ROOT / "catalogue" / "maple" / verify.maple_filename(*spec)
            mmc = verify.ROOT / "schemes" / verify.mmc_filename(*spec)
            with self.subTest(format=spec):
                total += verify.check(maple, *spec)
                lines = verify.maple_rows(maple, *spec)
                rows = verify.mmc_rows(mmc, *spec)
                for factors, values in zip(lines, rows, strict=True):
                    for factor, row in zip(factors, values, strict=True):
                        self.assertEqual(factor, list(map(str, row)))
        self.assertEqual(total, 9360599)

    def test_denominators_666(self):
        spec = (6, 6, 6, 151)
        path = verify.ROOT / "schemes" / verify.filename(*spec)
        terms, scales = verify.parse(path, *spec)
        self.assertEqual(dict(terms[93][2])[2*6+1], Fraction(-1, 8))
        self.assertEqual(lcm(*scales), 216)
        self.assertEqual(max(x.denominator for t in terms for row in t for _, x in row), 108)

    def test_corrupted_maple_and_json(self):
        spec = (6, 6, 6, 151)
        with TemporaryDirectory() as folder:
            name = verify.mmc_filename(*spec)
            data = json.loads((verify.ROOT / "schemes" / name).read_bytes())
            dest = Path(folder) / name
            self.assertEqual(data["w"][93][1*6+2], "-1/8")
            data["w"][93][1*6+2] = "1/8"
            dest.write_text(json.dumps(data))
            with self.assertRaisesRegex(ValueError, "Brent residual"):
                verify.check(dest, *spec)

            name = verify.maple_filename(*spec)
            src = verify.ROOT / "catalogue" / "maple" / name
            dest = Path(folder) / name
            dest.write_text(src.read_text().replace("-1/8", "1/8", 1))
            with self.assertRaisesRegex(ValueError, "Brent residual"):
                verify.check(dest, *spec)
            dest.write_text(src.read_text().replace("1..151", "1..150"))
            with self.assertRaisesRegex(ValueError, "check line"):
                verify.check(dest, *spec)


def mul(a, b):
    """Multiply 2 by 2 blocks. Flatten all four entries in row-major order."""
    return tuple(a[2*i]*b[j] + a[2*i+1]*b[2+j]
                 for i in range(2) for j in range(2))


def linear(weights, blocks):
    nz = [(w, block) for w, block in zip(weights, blocks) if w]
    return tuple(sum(w*block[i] for w, block in nz) for i in range(4))


class BlockTest(unittest.TestCase):
    def test_noncommuting_entries(self):
        for spec in [(4, 4, 6, 72), (6, 6, 6, 151), (3, 6, 20, 265)]:
            with self.subTest(format=spec):
                self.evaluate(*spec)

    def evaluate(self, m, k, n, rank):
        a = [(i, 1, i-2, 3) for i in range(m*k)]
        b = [(2, j-5, 1, -j) for j in range(k*n)]
        self.assertNotEqual(mul(a[0], b[0]), mul(b[0], a[0]))
        expected = []
        for i in range(m):
            for l in range(n):
                products = [mul(a[i*k+j], b[j*n+l]) for j in range(k)]
                expected.append(tuple(map(sum, zip(*products))))

        # Direct evaluation, independent of verify.parse and the generator.
        out = [[0]*4 for _ in expected]
        path = verify.ROOT / "schemes" / verify.filename(m, k, n, rank)
        for line in path.read_text().splitlines():
            values = list(map(Fraction, line.split()))
            u, v, w = values[:m*k], values[m*k:m*k+k*n], values[m*k+k*n:]
            block = mul(linear(u, a), linear(v, b))
            for q, weight in enumerate(w):
                for i in range(4):
                    out[q][i] += weight*block[i]
        self.assertEqual(list(map(tuple, out)), expected)


if __name__ == "__main__":
    unittest.main()

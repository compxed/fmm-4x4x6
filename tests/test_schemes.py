"""Regression tests. Run with python3 -m unittest discover -s tests."""
from fractions import Fraction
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
        for invalid in ("0.1", "1/0", "nan", "1/3"):
            with self.subTest(token=invalid), self.assertRaises(ValueError):
                verify.coefficient(invalid)

    def test_all_bounds(self):
        total = 0
        for spec in verify.BOUNDS:
            file = verify.ROOT / "schemes" / verify.filename(*spec)
            total += verify.check(file, *spec)
        self.assertEqual(total, 3922944)


def mul(a, b):
    """Multiply 2 by 2 blocks. Flatten all four entries in row-major order."""
    return tuple(a[2*i]*b[j] + a[2*i+1]*b[2+j]
                 for i in range(2) for j in range(2))


def linear(weights, blocks):
    nz = [(w, block) for w, block in zip(weights, blocks) if w]
    return tuple(sum(w*block[i] for w, block in nz) for i in range(4))


class BlockTest(unittest.TestCase):
    def test_noncommuting_entries(self):
        m, k, n = 4, 4, 6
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
        path = verify.ROOT / "schemes" / "4x4x6_72.txt"
        for line in path.read_text().splitlines():
            values = list(map(Fraction, line.split()))
            u, v, w = values[:16], values[16:40], values[40:]
            block = mul(linear(u, a), linear(v, b))
            for q, weight in enumerate(w):
                for i in range(4):
                    out[q][i] += weight*block[i]
        self.assertEqual(list(map(tuple, out)), expected)


if __name__ == "__main__":
    unittest.main()

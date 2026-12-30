"""Offline Boolean truth-table tests. NOT physical Tinkercad evidence."""
import unittest
PRIMES = {2, 3, 5, 7, 11, 13}
def raw(n):
    D,C,B,A = [bool(n & (1 << bit)) for bit in (3,2,1,0)]
    return ((not D and not C and B and not A) or (not D and not C and B and A) or (not D and C and not B and A) or (not D and C and B and A) or (D and not C and B and A) or (D and C and not B and A))
def simplified(n):
    D,C,B,A = [bool(n & (1 << bit)) for bit in (3,2,1,0)]
    return ((not D and not C and B) or (not D and C and A) or (not C and B and A) or (C and not B and A))
class PrimeDetectorTests(unittest.TestCase):
    def test_raw(self):
        for n in range(16):
            with self.subTest(input=n): self.assertEqual(raw(n), n in PRIMES)
    def test_simplified(self):
        for n in range(16):
            with self.subTest(input=n): self.assertEqual(simplified(n), n in PRIMES)
    def test_same(self):
        for n in range(16):
            with self.subTest(input=n): self.assertEqual(raw(n), simplified(n))
if __name__=="__main__": unittest.main()

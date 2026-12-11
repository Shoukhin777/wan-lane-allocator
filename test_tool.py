# Created and owned by Shoukhin.
import unittest
from tool import allocate
class Tests(unittest.TestCase):
    def test_proportions(self):
        self.assertEqual(allocate([100, 200, 300], 300), {"allocation":[50,100,150],"unallocated":0})
    def test_rounding(self):
        self.assertEqual(allocate([1,1,1],2)["allocation"],[1,1,0])
    def test_saturation(self):
        self.assertEqual(allocate([2,3],10),{"allocation":[2,3],"unallocated":5})
    def test_zero(self):
        self.assertEqual(allocate([0,0],1),{"allocation":[0,0],"unallocated":1})
    def test_invalid(self):
        for caps,req in [([],1),([-1],1),([True],1),([1],-1),([1],1.5)]:
            with self.assertRaises(ValueError): allocate(caps,req)
    def test_invariants(self):
        for a in range(5):
            for b in range(5):
                for req in range(12):
                    r=allocate([a,b],req)
                    self.assertEqual(sum(r["allocation"]),min(a+b,req))
                    self.assertTrue(all(0<=x<=c for x,c in zip(r["allocation"],[a,b])))
                    self.assertEqual(sum(r["allocation"])+r["unallocated"],req)

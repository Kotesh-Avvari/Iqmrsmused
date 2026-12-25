import unittest
from spc import flag_windows, ewma
class T(unittest.TestCase):
    def test_spike_flagged(self):
        w=[(400,8)]*10+[(400,40)]
        self.assertTrue(flag_windows(w)['flags'])
    def test_stable_not_flagged(self):
        self.assertEqual(flag_windows([(400,8)]*12)['flags'],[])
    def test_ewma(self): self.assertAlmostEqual(ewma([0,1],0.5)[1],0.5)
if __name__=='__main__': unittest.main()

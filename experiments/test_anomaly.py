import unittest, random
from anomaly import IsolationForest
class T(unittest.TestCase):
    def test_outlier_scores_higher(self):
        rng=random.Random(1); data=[[rng.gauss(0.02,0.003),rng.gauss(400,20)] for _ in range(100)]
        f=IsolationForest().fit(data)
        self.assertGreater(f.score([0.10,400]), f.score([0.02,400])+0.15)
if __name__=='__main__': unittest.main()

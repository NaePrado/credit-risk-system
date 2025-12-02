import unittest
from src.domain.risk_model import CreditAnalysis

class TestCreditAnalysis(unittest.TestCase):

    def test_high_score(self):
        analysis = CreditAnalysis(10000, 0)
        self.assertEqual(analysis.calculate_score(), 3000.0)

    def test_low_score(self):
        analysis = CreditAnalysis(2000, 1000)
        self.assertLess(analysis.calculate_score(), 1.0)

if __name__ == '__main__':
    unittest.main()

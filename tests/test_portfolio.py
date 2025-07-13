import unittest
import numpy as np
from src.fund import Fund
from src.portfolio import Portfolio

class TestPortfolio(unittest.TestCase):

    def setUp(self):
        self.fund1 = Fund("Test Fund 1", 0.05, 0.10)
        self.fund2 = Fund("Test Fund 2", 0.08, 0.15)
        self.funds = [self.fund1, self.fund2]
        self.allocations = [0.5, 0.5]
        self.portfolio = Portfolio(self.funds, self.allocations)

    def test_run_simulation(self):
        time_horizon = 1
        initial_investment = 10000
        portfolio_values = self.portfolio.run_simulation(time_horizon, initial_investment)
        self.assertEqual(portfolio_values.shape, (1000, 13))
        self.assertEqual(portfolio_values[0, 0], initial_investment)

    def test_get_percentiles(self):
        portfolio_values = np.array([[100, 110, 120], [100, 105, 110], [100, 115, 130]])
        percentiles = self.portfolio.get_percentiles(portfolio_values)
        self.assertEqual(len(percentiles), 5)
        self.assertTrue(5 in percentiles)
        self.assertTrue(25 in percentiles)
        self.assertTrue(50 in percentiles)
        self.assertTrue(75 in percentiles)
        self.assertTrue(95 in percentiles)

if __name__ == '__main__':
    unittest.main()

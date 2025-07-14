import numpy as np
from src.fund import Fund

class Portfolio:
    def __init__(self, funds, allocations):
        self.funds = funds
        self.allocations = allocations

    def run_simulation(self, time_horizon, initial_investment, monthly_withdrawal=0, withdrawal_rate=0):
        years = int(time_horizon)
        num_simulations = 1000
        portfolio_values = np.zeros((num_simulations, years * 12 + 1))
        portfolio_values[:, 0] = initial_investment

        for i in range(num_simulations):
            for t in range(1, years * 12 + 1):
                daily_returns = [fund.get_daily_return() for fund in self.funds]
                monthly_return = sum(daily_returns) * 30  # Approximate monthly return
                portfolio_values[i, t] = portfolio_values[i, t - 1] * (1 + monthly_return)

                if monthly_withdrawal > 0:
                    portfolio_values[i, t] -= monthly_withdrawal
                elif withdrawal_rate > 0:
                    monthly_withdrawal_amount = (initial_investment * withdrawal_rate) / 12
                    portfolio_values[i, t] -= monthly_withdrawal_amount

                if portfolio_values[i, t] < 0:
                    portfolio_values[i, t] = 0

        return portfolio_values

    def get_percentiles(self, portfolio_values):
        percentiles = [5, 25, 50, 75, 95]
        results = {}
        for p in percentiles:
            results[p] = np.percentile(portfolio_values, p, axis=0)
        return results

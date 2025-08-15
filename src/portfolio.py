import numpy as np

class Portfolio:
    def __init__(self, funds, allocations, num_simulations=1000):
        self.funds = funds
        self.allocations = allocations
        self.num_simulations = num_simulations

    def run_simulation(self, time_horizon, initial_investment, withdrawal_type='percentage', withdrawal_value=0.04):
        num_months = time_horizon * 12
        portfolio_values = np.zeros((self.num_simulations, num_months + 1))
        portfolio_values[:, 0] = initial_investment

        for i in range(self.num_simulations):
            for t in range(1, num_months + 1):
                # Calculate the weighted monthly return
                monthly_return = 0
                for fund, allocation in zip(self.funds, self.allocations):
                    monthly_return += fund.get_monthly_return() * allocation

                # Update portfolio value
                portfolio_values[i, t] = portfolio_values[i, t - 1] * (1 + monthly_return)

                # Apply withdrawal
                if withdrawal_type == 'percentage':
                    withdrawal_amount = portfolio_values[i, t] * (withdrawal_value / 12)
                else: # fixed amount
                    withdrawal_amount = withdrawal_value

                portfolio_values[i, t] -= withdrawal_amount

                # Ensure portfolio value doesn't go below zero
                if portfolio_values[i, t] < 0:
                    portfolio_values[i, t] = 0

        return portfolio_values

    def get_percentiles(self, portfolio_values):
        percentiles = [5, 25, 50, 75, 95]
        num_years = portfolio_values.shape[1] // 12

        # Get values at the end of each year
        yearly_values = portfolio_values[:, ::12]

        results = {}
        for p in percentiles:
            results[p] = np.percentile(yearly_values, p, axis=0)

        return results, yearly_values

import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from flask import Flask, render_template, request
from src.fund import Fund
from src.portfolio import Portfolio
import matplotlib.pyplot as plt
import io
import base64
import numpy as np

app = Flask(__name__)

PRESELECTED_FUNDS = {
    "VTSAX": {"growth_rate": 0.10, "volatility": 0.15},
    "VTI": {"growth_rate": 0.09, "volatility": 0.14},
    "VBTLX": {"growth_rate": 0.03, "volatility": 0.03},
}

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        # Get user input from the form
        funds_data = []
        total_allocation = 0
        for i in range(len(PRESELECTED_FUNDS)):
            fund_name = request.form.get(f'fund_{i}')
            if fund_name:
                allocation = float(request.form.get(f'allocation_{i}', 0)) / 100
                funds_data.append({
                    "name": fund_name,
                    "growth_rate": float(request.form.get(f'growth_{i}')) / 100,
                    "volatility": float(request.form.get(f'volatility_{i}')) / 100,
                    "allocation": allocation,
                })
                total_allocation += allocation

        if not np.isclose(total_allocation, 1.0):
            return render_template('index.html', funds=PRESELECTED_FUNDS, error="Total allocation must be 100%")

        time_horizon = int(request.form.get('time_horizon'))
        initial_investment = float(request.form.get('initial_investment'))

        withdrawal_type = request.form.get('withdrawal_type')
        if withdrawal_type == 'percentage':
            withdrawal_value = float(request.form.get('withdrawal_rate', 0)) / 100
        else:
            withdrawal_value = float(request.form.get('withdrawal_amount', 0))

        # Create Fund and Portfolio objects
        funds = [Fund(f['name'], f['growth_rate'], f['volatility']) for f in funds_data]
        allocations = [f['allocation'] for f in funds_data]
        portfolio = Portfolio(funds, allocations)

        # Run simulation
        portfolio_values = portfolio.run_simulation(time_horizon, initial_investment, withdrawal_type, withdrawal_value)
        percentiles, yearly_values = portfolio.get_percentiles(portfolio_values)

        # Generate plot
        img = io.BytesIO()
        plt.figure(figsize=(10, 6))

        years = np.arange(time_horizon + 1)

        # Plot individual simulations
        for i in range(yearly_values.shape[0]):
            plt.plot(years, yearly_values[i, :], color='grey', alpha=0.1)

        # Plot percentiles
        plt.plot(years, percentiles[5], color='red', linestyle='--', label='5th Percentile')
        plt.plot(years, percentiles[25], color='orange', linestyle='--', label='25th Percentile')
        plt.plot(years, percentiles[50], color='blue', label='50th Percentile')
        plt.plot(years, percentiles[75], color='green', linestyle='--', label='75th Percentile')
        plt.plot(years, percentiles[95], color='purple', linestyle='--', label='95th Percentile')

        plt.title('Portfolio Simulation')
        plt.xlabel('Years')
        plt.ylabel('Portfolio Value')
        plt.legend()
        plt.grid(True)
        plt.ylim(0, initial_investment * 2)
        plt.savefig(img, format='png')
        img.seek(0)
        plot_url = base64.b64encode(img.getvalue()).decode()

        return render_template('index.html', plot_url=plot_url, funds=PRESELECTED_FUNDS)

    return render_template('index.html', funds=PRESELECTED_FUNDS)

if __name__ == '__main__':
    app.run(debug=True)

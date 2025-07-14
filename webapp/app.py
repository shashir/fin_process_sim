from flask import Flask, render_template, request
from src.fund import Fund
from src.portfolio import Portfolio
import matplotlib.pyplot as plt
import io
import base64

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
        for i in range(len(PRESELECTED_FUNDS)):
            fund_name = request.form.get(f'fund_{i}')
            if fund_name:
                funds_data.append({
                    "name": fund_name,
                    "growth_rate": float(request.form.get(f'growth_{i}')),
                    "volatility": float(request.form.get(f'volatility_{i}')),
                    "allocation": float(request.form.get(f'allocation_{i}', 0)) / 100,
                })

        time_horizon = int(request.form.get('time_horizon'))
        initial_investment = float(request.form.get('initial_investment'))
        withdrawal_rate = float(request.form.get('withdrawal_rate', 0)) / 100

        # Create Fund and Portfolio objects
        funds = [Fund(f['name'], f['growth_rate'], f['volatility']) for f in funds_data]
        allocations = [f['allocation'] for f in funds_data]
        portfolio = Portfolio(funds, allocations)

        # Run simulation
        portfolio_values = portfolio.run_simulation(time_horizon, initial_investment, withdrawal_rate=withdrawal_rate)
        percentiles = portfolio.get_percentiles(portfolio_values)

        # Generate plot
        img = io.BytesIO()
        plt.figure(figsize=(10, 6))

        years = np.arange(portfolio_values.shape[1]) / 12

        # Plot individual simulations
        for i in range(portfolio_values.shape[0]):
            plt.plot(years, portfolio_values[i, :], color='grey', alpha=0.1)

        # Plot percentiles
        plt.plot(years, percentiles[50], color='blue', label='50th Percentile')
        plt.fill_between(years, percentiles[25], percentiles[75], color='blue', alpha=0.2, label='25th-75th Percentile')
        plt.fill_between(years, percentiles[5], percentiles[95], color='blue', alpha=0.1, label='5th-95th Percentile')

        plt.title('Portfolio Simulation')
        plt.xlabel('Years')
        plt.ylabel('Portfolio Value')
        plt.legend()
        plt.grid(True)
        plt.ylim(0, percentiles[95][-1] * 1.1)
        plt.savefig(img, format='png')
        img.seek(0)
        plot_url = base64.b64encode(img.getvalue()).decode()

        return render_template('index.html', plot_url=plot_url, funds=PRESELECTED_FUNDS)

    return render_template('index.html', funds=PRESELECTED_FUNDS)

if __name__ == '__main__':
    app.run(debug=True)

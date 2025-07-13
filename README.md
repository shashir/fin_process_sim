# Portfolio Monte Carlo Simulation

This project contains a Python library and a web application for running Monte Carlo simulations of investment portfolios.

## Getting Started

### Prerequisites

* Python 3.6+
* pip

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/shashir/fin_process_sim.git
   cd fin_process_sim
   ```

2. **Create and activate a virtual environment (optional but recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. **Install the dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Web Application

To run the web application, execute the following command:

```bash
python webapp/app.py
```

Then, open your web browser and navigate to `http://127.0.0.1:5000`.

The web application allows you to:

*   Select from pre-defined funds or customize their parameters.
*   Define your portfolio allocation.
*   Set the simulation time horizon, initial investment, and withdrawal rate.
*   View a plot of the simulation results, including percentile bands.

### Python Library

The `src` directory contains the `Fund` and `Portfolio` classes, which can be used to run simulations programmatically. See the `Monte_Carlo_Simulation.ipynb` notebook for an example.

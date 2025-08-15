import numpy as np

class Fund:
    def __init__(self, name, growth_rate, volatility):
        self.name = name
        self.growth_rate = growth_rate
        self.volatility = volatility

    def get_monthly_return(self):
        return np.random.normal(self.growth_rate / 12, self.volatility / np.sqrt(12))

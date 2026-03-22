import requests
from converters import CurrencyConverter

class UsdRubConverter(CurrencyConverter):
    def __init__(self, currency="RUB"):
        self.currency = currency
        self.rates = self.get_rates() or {}

    def get_rates(self):
        try:
            response = requests.get("https://api.exchangerate-api.com/v4/latest/USD", timeout=5)
            response.raise_for_status()
            return response.json()['rates']
        except (requests.RequestException, KeyError):
            print("Error fetching rates")
            return {}

    def convert(self, amount):
        if not self.rates or self.currency not in self.rates:
            print(f"Rate for {self.currency} not available")
            return None
        return amount * self.rates[self.currency]

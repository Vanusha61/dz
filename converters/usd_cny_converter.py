import requests, json, time, os
from converters import CurrencyConverter

class UsdCnyConverter(CurrencyConverter):
    def __init__(self, currency="CNY", api_url="https://api.exchangerate-api.com/v4/latest/USD",
                 cache_file="exchange_rates.json", cache_expiry=3600):
        self.currency = currency
        self.api_url = api_url
        self.cache_file = cache_file
        self.cache_expiry = cache_expiry
        self.rates = self.get_rates() or {}

    def _load_from_cache(self):
        if os.path.exists(self.cache_file):
            try:
                with open(self.cache_file, 'r') as f:
                    data = json.load(f)
                    if time.time() - data['timestamp'] < self.cache_expiry:
                        return data['rates']
            except (json.JSONDecodeError, KeyError):
                print("Invalid cache file. Fetching from API.")
        return None

    def _save_to_cache(self, rates):
        try:
            with open(self.cache_file, 'w') as f:
                json.dump({'timestamp': time.time(), 'rates': rates}, f)
        except IOError as e:
            print(f"Error saving to cache: {e}")

    def get_rates(self):
        rates = self._load_from_cache()
        if rates:
            return rates
        try:
            response = requests.get(self.api_url, timeout=5)
            response.raise_for_status()
            data = response.json()
            rates = data['rates']
            self._save_to_cache(rates)
            return rates
        except (requests.RequestException, json.JSONDecodeError, KeyError) as e:
            print(f"Error fetching rates: {e}")
            return None

    def convert(self, amount):
        if not self.rates or self.currency not in self.rates:
            print(f"Rate for {self.currency} not available")
            return None
        return amount * self.rates[self.currency]
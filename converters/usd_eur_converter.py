import requests, json, logging, time
from converters import CurrencyConverter

class UsdEurConverter(CurrencyConverter):
    def __init__(self, currency="EUR", max_retries=3, retry_delay=2):
        self.currency = currency
        self.max_retries = max_retries
        self.retry_delay = retry_delay
        self.logger = self._setup_logger()
        self.rates = self.get_rates() or {}

    def _setup_logger(self):
        logger = logging.getLogger(__name__)
        logger.setLevel(logging.INFO)
        if not logger.handlers:
            ch = logging.StreamHandler()
            formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
            ch.setFormatter(formatter)
            logger.addHandler(ch)
        return logger

    def get_rates(self):
        for attempt in range(self.max_retries):
            try:
                response = requests.get("https://api.exchangerate-api.com/v4/latest/USD", timeout=10)
                response.raise_for_status()
                data = response.json()
                return data['rates']
            except requests.exceptions.RequestException as e:
                self.logger.error(f"Request failed (attempt {attempt + 1}/{self.max_retries}): {e}")
                if attempt < self.max_retries - 1:
                    time.sleep(self.retry_delay)
            except (json.JSONDecodeError, KeyError) as e:
                self.logger.error(f"Error processing JSON response: {e}")
                return None
        self.logger.error("Max retries reached. Unable to fetch rates.")
        return None

    def convert(self, amount):
        if not self.rates or self.currency not in self.rates:
            self.logger.error(f"Rate for {self.currency} not available")
            return None
        return amount * self.rates[self.currency]
from abc import ABC, abstractmethod

class CurrencyConverter(ABC):
    @abstractmethod
    def convert(self, amount):
        """Конвертирует USD в нужную валюту"""
        pass
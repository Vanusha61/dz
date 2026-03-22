import asyncio
from converters import *

def main():
    amount = int(input('Введите значение в USD: \n'))

    # Список всех конвертеров с валютой
    converters = [
        ("RUB", UsdRubConverter()),
        ("EUR", UsdEurConverter()),
        ("GBP", UsdGbpConverter()),
        ("CNY", UsdCnyConverter())
    ]

    # Цикл по всем конвертерам — DRY, KISS, SOLID
    for currency, converter in converters:
        print(f"{amount} USD to {currency}: {converter.convert(amount)}")


if __name__ == "__main__":
    main()
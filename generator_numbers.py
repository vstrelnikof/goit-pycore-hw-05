import re
from typing import Callable

def generator_numbers(text: str):
    """Повертає генератор чисел із тексту."""
    # Використовуємо регулярний вираз для пошуку чисел з плаваючою точкою
    pattern = r"\b\d+(?:\.\d+)?\b"
    for match in re.findall(pattern, text):
        yield float(match)

def sum_profit(text: str, func: Callable) -> float:
    """Підсумовує всі числа, знайдені генератором."""
    return sum(func(text))

if __name__ == "__main__":
    text = "Загальний дохід працівника складається з декількох частин: " \
    "1000.01 як основний дохід, доповнений додатковими надходженнями 27.45 і 324.00 доларів."
    total_income = sum_profit(text, generator_numbers)
    print(f"Загальний дохід: {total_income}")  # 1351.46
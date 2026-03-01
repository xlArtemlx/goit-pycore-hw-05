import re
from functools import lru_cache
from typing import Callable, Generator


def caching_fibonacci():

    @lru_cache(maxsize=None)
    def fibonacci(n: int) -> int:
        if n <= 0:
            return 0
        if n == 1:
            return 1

        return fibonacci(n - 1) + fibonacci(n - 2)

    return fibonacci



def generator_numbers(text: str) -> Generator[float, None, None]:
    pattern = r'(?:(?<=\s)|^)(\d+(?:\.\d+)?)(?=(?:\s|$))'

    for match in re.finditer(pattern, text):
        yield float(match.group(1))


def sum_profit(text: str, func: Callable[[str], Generator[float, None, None]]) -> float:
    return sum(func(text))


# Example usage
fib = caching_fibonacci()
print(fib(10))  # 55
print(fib(15))  # 610

text = (
    "Загальний дохід працівника складається з декількох частин: "
    "1000.01 як основний дохід, доповнений додатковими надходженнями "
    "27.45 і 324.00 доларів."
)
total_income = sum_profit(text, generator_numbers)
print(f"Загальний дохід: {total_income:.2f}")
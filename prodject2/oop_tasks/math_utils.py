"""Задача 2.4 — клас MathUtils (лише статичні методи)."""


def _check_int(n, name="n"):
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError(f"{name} має бути цілим числом")


class MathUtils:
    """Набір математичних функцій. Створювати об'єкти не потрібно."""

    @staticmethod
    def gcd(a, b):
        """Найбільший спільний дільник (алгоритм Евкліда). ``gcd(0, 0) == 0``."""
        _check_int(a, "a")
        _check_int(b, "b")
        a, b = abs(a), abs(b)
        while b:
            a, b = b, a % b
        return a

    @staticmethod
    def is_prime(n):
        """Повертає ``True``, якщо ``n`` — просте число."""
        _check_int(n)
        if n < 2:
            return False
        if n % 2 == 0:
            return n == 2
        i = 3
        while i * i <= n:
            if n % i == 0:
                return False
            i += 2
        return True

    @staticmethod
    def factorial(n):
        """Факторіал ``n`` (``n >= 0``)."""
        _check_int(n)
        if n < 0:
            raise ValueError("Факторіал визначений для n >= 0")
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result

    @staticmethod
    def fibonacci(n):
        """``n``-те число Фібоначчі (``F(0)=0``, ``F(1)=1``)."""
        _check_int(n)
        if n < 0:
            raise ValueError("n має бути невід'ємним")
        a, b = 0, 1
        for _ in range(n):
            a, b = b, a + b
        return a

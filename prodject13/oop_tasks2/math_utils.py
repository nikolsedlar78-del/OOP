"""Задача 2.4 — клас MathUtils."""

import math


def _check_int(name, value):
    """Перевіряє, що значення — ціле число (не bool)."""
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{name} має бути цілим числом")


class MathUtils:
    """Набір математичних функцій. Лише статичні методи, об'єкти не потрібні.

    Методи:
        gcd(a, b): найбільший спільний дільник.
        is_prime(n): чи є число простим.
        factorial(n): факторіал n.
        fibonacci(n): n-не число Фібоначчі (0-ве = 0, 1-ше = 1).
    """

    @staticmethod
    def gcd(a, b):
        """Повертає НСД двох цілих чисел (завжди невід'ємний)."""
        _check_int("a", a)
        _check_int("b", b)
        a, b = abs(a), abs(b)
        while b:
            a, b = b, a % b
        return a

    @staticmethod
    def is_prime(n):
        """Повертає True, якщо n — просте число (n >= 2)."""
        _check_int("n", n)
        if n < 2:
            return False
        for d in range(2, math.isqrt(n) + 1):
            if n % d == 0:
                return False
        return True

    @staticmethod
    def factorial(n):
        """Повертає n! для цілого n >= 0."""
        _check_int("n", n)
        if n < 0:
            raise ValueError("Факторіал визначений лише для n >= 0")
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result

    @staticmethod
    def fibonacci(n):
        """Повертає n-не число Фібоначчі для цілого n >= 0."""
        _check_int("n", n)
        if n < 0:
            raise ValueError("n не може бути від'ємним")
        a, b = 0, 1
        for _ in range(n):
            a, b = b, a + b
        return a

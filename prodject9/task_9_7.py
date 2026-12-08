"""Задача 9.7: контракти (передумови та післяумови) через декоратори."""
import functools


class ContractError(Exception):
    """Порушення контракту.

    Атрибути:
        kind: 'precondition' або 'postcondition'.
        message: опис порушеної умови.
        func_name: ім'я функції.
    """

    def __init__(self, kind, message, func_name):
        self.kind = kind
        self.message = message
        self.func_name = func_name
        super().__init__(f"{func_name}: {kind} порушено: {message}")


def requires(pred, msg):
    """Передумова: pred(*args, **kwargs) має бути True перед викликом."""
    def deco(fn):
        @functools.wraps(fn)
        def wrapper(*args, **kwargs):
            if not pred(*args, **kwargs):
                raise ContractError("precondition", msg, fn.__name__)
            return fn(*args, **kwargs)
        return wrapper
    return deco


def ensures(pred, msg):
    """Післяумова: pred(result, *args, **kwargs) має бути True після виклику."""
    def deco(fn):
        @functools.wraps(fn)
        def wrapper(*args, **kwargs):
            result = fn(*args, **kwargs)
            if not pred(result, *args, **kwargs):
                raise ContractError("postcondition", msg, fn.__name__)
            return result
        return wrapper
    return deco


@requires(lambda n: n >= 0, "n має бути >= 0")
@ensures(lambda r, n: r * r <= n < (r + 1) ** 2, "r*r <= n < (r+1)^2")
def isqrt(n):
    """Цілий квадратний корінь (бінарний пошук)."""
    lo, hi = 0, n + 1
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid * mid <= n:
            lo = mid
        else:
            hi = mid
    return lo


class Stack:
    """Простий стек."""

    def __init__(self):
        self._items = []

    def push(self, x):
        """Додає елемент на вершину."""
        self._items.append(x)

    @requires(lambda self: len(self._items) > 0, "стек не порожній")
    def pop(self):
        """Знімає й повертає верхній елемент."""
        return self._items.pop()

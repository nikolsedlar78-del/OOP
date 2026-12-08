"""Задача 9.9: тип Result (ok / err)."""


class ResultError(Exception):
    """Базовий виняток модуля Result."""


class UnwrapError(ResultError):
    """unwrap() викликано на err-результаті.

    Атрибути:
        error: значення помилки, що зберігалося в Result.
    """

    def __init__(self, error):
        self.error = error
        super().__init__(f"unwrap() на err: {error!r}")


class Result:
    """Результат обчислення: успіх зі значенням або помилка."""

    def __init__(self, value=None, error=None, _ok=True):
        self._value = value
        self._error = error
        self._ok = _ok

    @classmethod
    def ok(cls, value):
        """Створює успішний результат."""
        return cls(value=value, _ok=True)

    @classmethod
    def err(cls, error):
        """Створює результат-помилку."""
        return cls(error=error, _ok=False)

    def is_ok(self):
        """True, якщо це успіх."""
        return self._ok

    @property
    def error(self):
        """Помилка (None для ok)."""
        return self._error

    def map(self, fn):
        """Застосовує fn до значення успіху; err повертається без змін."""
        return Result.ok(fn(self._value)) if self._ok else self

    def unwrap(self):
        """Повертає значення або кидає UnwrapError для err."""
        if not self._ok:
            raise UnwrapError(self._error)
        return self._value

    def unwrap_or(self, default):
        """Повертає значення або default для err."""
        return self._value if self._ok else default

    def __eq__(self, other):
        if not isinstance(other, Result):
            return NotImplemented
        return (self._ok, self._value, repr(self._error)) == (
            other._ok, other._value, repr(other._error))

    def __repr__(self):
        return f"Ok({self._value!r})" if self._ok else f"Err({self._error!r})"


def safe_div(a, b):
    """Ділення, що повертає Result (err(ZeroDivisionError) при b == 0)."""
    if b == 0:
        return Result.err(ZeroDivisionError("ділення на нуль"))
    return Result.ok(a / b)


def parse_int(s):
    """Розбір цілого числа, що повертає Result (err(ValueError) при помилці)."""
    try:
        return Result.ok(int(s))
    except (ValueError, TypeError) as e:
        return Result.err(e if isinstance(e, ValueError) else ValueError(str(e)))

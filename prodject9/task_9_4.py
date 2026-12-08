"""Задача 9.4: повторні спроби виклику."""


class RetryError(Exception):
    """Усі спроби вичерпано.

    Атрибути:
        errors: список винятків усіх невдалих спроб.
    """

    def __init__(self, errors):
        self.errors = list(errors)
        super().__init__(f"усі {len(self.errors)} спроб(и) невдалі")


def retry(fn, attempts, exceptions=(Exception,)):
    """Викликає fn() до першого успіху, але не більше attempts разів.

    Ловить лише винятки з `exceptions`. Після вичерпання спроб кидає
    RetryError зі списком усіх помилок.
    """
    if attempts < 1:
        raise ValueError("attempts має бути >= 1")
    errors = []
    for _ in range(attempts):
        try:
            return fn()
        except exceptions as e:
            errors.append(e)
    raise RetryError(errors)


class Flaky:
    """«Нестабільна» функція: перші `fail_times` викликів кидають помилку."""

    def __init__(self, fail_times, exc=ConnectionError):
        self.fail_times = fail_times
        self.exc = exc
        self.calls = 0

    def __call__(self):
        self.calls += 1
        if self.calls <= self.fail_times:
            raise self.exc(f"збій №{self.calls}")
        return "ok"

"""Задача 9.8: клас з інваріантом."""


class InvariantError(Exception):
    """Порушення інваріанта.

    Атрибути:
        message: опис.
        lo, hi: значення, які порушили б інваріант.
    """

    def __init__(self, message, lo, hi):
        self.message = message
        self.lo = lo
        self.hi = hi
        super().__init__(f"{message} (lo={lo}, hi={hi})")


class Interval:
    """Відрізок [lo, hi] з інваріантом lo <= hi.

    Методи-мутатори спершу обчислюють нові межі й перевіряють інваріант,
    тому при помилці об'єкт не змінюється.
    """

    def __init__(self, lo, hi):
        self._check(lo, hi)
        self.lo = lo
        self.hi = hi

    @staticmethod
    def _check(lo, hi):
        """Кидає InvariantError, якщо lo > hi."""
        if lo > hi:
            raise InvariantError("порушено інваріант lo <= hi", lo, hi)

    def _set(self, lo, hi):
        self._check(lo, hi)
        self.lo, self.hi = lo, hi

    def shift(self, d):
        """Зсуває обидві межі на d."""
        self._set(self.lo + d, self.hi + d)

    def widen(self, k):
        """Розширює відрізок на k з обох боків (k < 0 звужує)."""
        self._set(self.lo - k, self.hi + k)

    def set_lo(self, x):
        """Встановлює нижню межу."""
        self._set(x, self.hi)

    def __repr__(self):
        return f"Interval({self.lo}, {self.hi})"

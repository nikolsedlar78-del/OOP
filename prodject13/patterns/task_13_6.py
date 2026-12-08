"""Задача 13.6 — патерн Strategy."""

import operator
from abc import ABC, abstractmethod


class SortStrategy(ABC):
    """Абстракція алгоритму сортування.

    sort() не змінює вхідні дані, а повертає новий список. Порівняння
    виконується через less(a, b) («a строго менше b»), тому всі стратегії
    стабільні, а підрахунок порівнянь можна підключити ззовні.
    """

    @abstractmethod
    def sort(self, items, less=operator.lt):
        """Повертає відсортований список."""


class BubbleSort(SortStrategy):
    """Сортування бульбашкою."""

    def sort(self, items, less=operator.lt):
        a = list(items)
        for i in range(len(a)):
            swapped = False
            for j in range(len(a) - 1 - i):
                if less(a[j + 1], a[j]):
                    a[j], a[j + 1] = a[j + 1], a[j]
                    swapped = True
            if not swapped:
                break
        return a


class InsertionSort(SortStrategy):
    """Сортування вставками."""

    def sort(self, items, less=operator.lt):
        a = list(items)
        for i in range(1, len(a)):
            key = a[i]
            j = i - 1
            while j >= 0 and less(key, a[j]):
                a[j + 1] = a[j]
                j -= 1
            a[j + 1] = key
        return a


class MergeSort(SortStrategy):
    """Сортування злиттям."""

    def sort(self, items, less=operator.lt):
        a = list(items)
        if len(a) <= 1:
            return a
        mid = len(a) // 2
        left = self.sort(a[:mid], less)
        right = self.sort(a[mid:], less)
        merged, i, j = [], 0, 0
        while i < len(left) and j < len(right):
            if less(right[j], left[i]):
                merged.append(right[j])
                j += 1
            else:
                merged.append(left[i])
                i += 1
        return merged + left[i:] + right[j:]


class ComparisonCounter(SortStrategy):
    """Стратегія-обгортка, що лічить кількість порівнянь внутрішньої стратегії."""

    def __init__(self, inner):
        if not isinstance(inner, SortStrategy):
            raise TypeError("inner має бути SortStrategy")
        self._inner = inner
        self._comparisons = 0

    @property
    def comparisons(self):
        """Скільки порівнянь зроблено від створення або останнього reset()."""
        return self._comparisons

    def reset(self):
        """Обнуляє лічильник."""
        self._comparisons = 0

    def sort(self, items, less=operator.lt):
        def counted(a, b):
            self._comparisons += 1
            return less(a, b)

        return self._inner.sort(items, counted)


class Sorter:
    """Контекст патерну Strategy: сортує вибраною стратегією.

    Стратегію можна замінити під час виконання (set_strategy). Sorter
    залежить лише від абстракції SortStrategy.
    """

    def __init__(self, strategy):
        self.set_strategy(strategy)

    def set_strategy(self, strategy):
        """Змінює стратегію сортування."""
        if not isinstance(strategy, SortStrategy):
            raise TypeError("strategy має бути SortStrategy")
        self._strategy = strategy

    def sort(self, items):
        """Повертає відсортований список за поточною стратегією."""
        return self._strategy.sort(items)


def main():
    """Демонстрація, зокрема нова стратегія без зміни Sorter."""
    data = [5, 2, 9, 1, 5, 6]
    sorter = Sorter(BubbleSort())
    print("13.6:", sorter.sort(data))
    sorter.set_strategy(MergeSort())  # заміна під час виконання
    print("      ", sorter.sort(data))
    counter = ComparisonCounter(InsertionSort())
    sorter.set_strategy(counter)
    sorter.sort(data)
    print("       порівнянь (вставками):", counter.comparisons)

    class ReverseSort(SortStrategy):  # нова стратегія — лише новий клас
        def sort(self, items, less=operator.lt):
            return MergeSort().sort(items, lambda a, b: less(b, a))

    sorter.set_strategy(ReverseSort())
    assert sorter.sort(data) == [9, 6, 5, 5, 2, 1]


if __name__ == "__main__":
    main()

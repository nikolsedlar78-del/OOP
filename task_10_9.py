"""Задача 10.9: співробітники, групування й агрегати."""
import heapq
from collections import defaultdict
from dataclasses import dataclass


@dataclass(frozen=True)
class Employee:
    """Співробітник: ім'я, відділ, зарплата."""

    name: str
    dept: str
    salary: float


def sort_employees(items):
    """Сортує за відділом (зростання), у відділі — за зарплатою (спадання)."""
    return sorted(items, key=lambda e: (e.dept, -e.salary))


def group_by(items, key):
    """Групує елементи за key(item) → dict зі списками (порядок збережено)."""
    groups = defaultdict(list)
    for item in items:
        groups[key(item)].append(item)
    return dict(groups)


def top_n(items, n, key=lambda e: e.salary):
    """n елементів із найбільшим key (за замовчуванням — зарплата)."""
    if n < 0:
        raise ValueError("n має бути >= 0")
    return heapq.nlargest(n, items, key=key)


def dept_totals(items):
    """Сума зарплат за відділами: {dept: total}."""
    totals = defaultdict(float)
    for e in items:
        totals[e.dept] += e.salary
    return dict(totals)

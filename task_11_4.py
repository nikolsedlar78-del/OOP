"""Задача 11.4 (S): розділення відповідальностей Report."""
from abc import ABC, abstractmethod
from dataclasses import dataclass


# ---------- ПОГАНИЙ КОД (до рефакторингу): клас робить усе ----------
class LegacyReport:
    """Лічить статистику, форматує текст і зберігає у файл — три причини змін."""

    def __init__(self, title, numbers):
        self.title, self.numbers = title, list(numbers)

    def sum(self):
        return sum(self.numbers)

    def avg(self):
        return sum(self.numbers) / len(self.numbers) if self.numbers else 0.0

    def to_text(self):
        return f"Report: {self.title}\nSum: {self.sum()}\nAvg: {self.avg():.2f}"

    def save(self, path):
        with open(path, "w", encoding="utf-8") as f:
            f.write(self.to_text())


# ---------- ПІСЛЯ РЕФАКТОРИНГУ ----------
@dataclass(frozen=True)
class ReportData:
    """Дані звіту та статистика (єдина відповідальність: обчислення)."""

    title: str
    numbers: tuple = ()

    def __post_init__(self):
        object.__setattr__(self, "numbers", tuple(self.numbers))

    def sum(self):
        """Сума чисел."""
        return sum(self.numbers)

    def avg(self):
        """Середнє (0.0 для порожніх даних)."""
        return sum(self.numbers) / len(self.numbers) if self.numbers else 0.0


class Formatter(ABC):
    """Абстракція форматувальника."""

    @abstractmethod
    def format(self, data):
        """Перетворює ReportData на рядок."""


class TextFormatter(Formatter):
    """Текстовий формат (ідентичний старому to_text)."""

    def format(self, data):
        return f"Report: {data.title}\nSum: {data.sum()}\nAvg: {data.avg():.2f}"


class CsvFormatter(Formatter):
    """CSV-формат — додано без змін існуючого коду."""

    def format(self, data):
        return f"title,sum,avg\n{data.title},{data.sum()},{data.avg():.2f}"


class Saver(ABC):
    """Абстракція сховища."""

    @abstractmethod
    def save(self, name, content):
        """Зберігає content під ім'ям name."""


class FileSaver(Saver):
    """Запис у файл."""

    def save(self, name, content):
        with open(name, "w", encoding="utf-8") as f:
            f.write(content)


class MemorySaver(Saver):
    """Збереження в пам'яті (для тестів)."""

    def __init__(self):
        self.files = {}

    def save(self, name, content):
        self.files[name] = content


def make_report(data, formatter, saver, name):
    """Форматує дані й зберігає; повертає текст."""
    content = formatter.format(data)
    saver.save(name, content)
    return content

"""Задача 12.7 — Pure Fabrication."""

from ._check import raises


class Invoice:
    """Рахунок із номером і сумою; лише дані й правила предметної області.

    Зберігати себе він не вміє: це не його відповідальність.
    Номер і сума доступні лише для читання, бо їх потребує сховище.
    """

    def __init__(self, number, amount):
        """Створює рахунок; сума не може бути від'ємною."""
        if isinstance(amount, bool) or not isinstance(amount, (int, float)):
            raise TypeError("Сума має бути числом")
        if amount < 0:
            raise ValueError("Сума не може бути від'ємною")
        if number is None or number == "":
            raise ValueError("Номер не вказаний")
        self._number = number
        self._amount = amount

    @property
    def number(self):
        """Номер рахунку."""
        return self._number

    @property
    def amount(self):
        """Сума рахунку."""
        return self._amount


class InvoiceRepository:
    """Сховище рахунків.

    GRASP: Pure Fabrication. У предметній області немає «сховища рахунків»,
    ми вигадали цей клас, щоб Invoice лишився зв'язним (High Cohesion) і не
    залежав від способу зберігання. Сховище можна замінити (файл, БД)
    без змін в Invoice.
    """

    def __init__(self):
        self._by_number = {}

    def save(self, invoice):
        """Зберігає рахунок; запис із тим самим номером замінюється."""
        if not isinstance(invoice, Invoice):
            raise TypeError("Можна зберігати лише об'єкти Invoice")
        self._by_number[invoice.number] = invoice

    def find(self, number):
        """Повертає рахунок за номером або None, якщо його немає."""
        return self._by_number.get(number)

    def total_amount(self):
        """Повертає суму всіх збережених рахунків."""
        return sum(invoice.amount for invoice in self._by_number.values())


def main():
    """Демонстрація та перевірки."""
    repo = InvoiceRepository()
    assert repo.find("A-1") is None  # порожнє сховище
    assert repo.total_amount() == 0
    repo.save(Invoice("A-1", 100))
    repo.save(Invoice("A-2", 250.5))
    assert repo.find("A-1").amount == 100
    assert repo.total_amount() == 350.5
    repo.save(Invoice("A-1", 40))  # заміна запису
    assert repo.find("A-1").amount == 40
    assert repo.total_amount() == 290.5
    assert raises(ValueError, Invoice, "A-3", -5)
    assert not hasattr(Invoice, "save")  # рахунок не вміє зберігати себе
    print(f"12.7: рахунків на суму {repo.total_amount()}")


if __name__ == "__main__":
    main()

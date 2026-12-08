"""Задача 12.10 — Кінотеатр: бронювання місць.

Таблиця відповідальностей:

| Відповідальність                                  | Клас              | Принцип GRASP        |
|---------------------------------------------------|-------------------|----------------------|
| Знати місця сеансу та які з них зайняті           | Session           | Information Expert   |
| Створити бронь під час бронювання місця           | Session           | Creator              |
| Порахувати ціну місця залежно від правила         | PriceRule         | Polymorphism         |
|   (Standard, Vip) без if за типом                 | Standard, Vip     | Protected Variations |
| Зберігати факт броні (бронь не вміє зберігати себе) | BookingRepository | Pure Fabrication     |
| Прийняти запит, викликати логіку, сформувати      | BookingController | Controller           |
|   відповідь {"ok": ..., "error": ...}             |                   |                      |
| Описати бронь (сеанс, місце, ціна), незмінно      | Booking           | High Cohesion        |
| Помилка «місце зайняте / не існує»                | SeatError         | Information Expert   |
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass

from ._check import raises


class SeatError(ValueError):
    """Місце зайняте або не існує."""


class PriceRule(ABC):
    """Правило ціни місця; змінна частина, відокремлена від Session."""

    @abstractmethod
    def price(self, base, seat):
        """Повертає ціну місця seat при базовій ціні base."""


class Standard(PriceRule):
    """Звичайна ціна: базова."""

    def price(self, base, seat):
        return base


class Vip(PriceRule):
    """VIP-ціна: базова + 50 %."""

    def price(self, base, seat):
        return round(base * 1.5, 2)


@dataclass(frozen=True)
class Booking:
    """Незмінна бронь: назва сеансу, місце та ціна."""

    session_title: str
    seat: str
    price: float


class Session:
    """Кіносеанс: назва, множина місць, базова ціна та правило ціни.

    GRASP: Information Expert і Creator. Лише сеанс знає, які місця існують
    і які з них зайняті, тож він перевіряє місце й створює Booking.
    """

    def __init__(self, title, seats, base_price, rule=None):
        """Створює сеанс; rule за замовчуванням — Standard."""
        seats = frozenset(seats)
        if not seats:
            raise ValueError("Сеанс має мати хоча б одне місце")
        if isinstance(base_price, bool) or not isinstance(base_price, (int, float)):
            raise TypeError("Ціна має бути числом")
        if base_price < 0:
            raise ValueError("Ціна не може бути від'ємною")
        self._title = title
        self._seats = seats
        self._taken = set()
        self._base_price = base_price
        self._rule = rule if rule is not None else Standard()

    def book(self, seat):
        """Бронює місце й повертає Booking; інакше кидає SeatError."""
        if seat not in self._seats:
            raise SeatError(f"Місця {seat} не існує")
        if seat in self._taken:
            raise SeatError(f"Місце {seat} зайняте")
        price = self._rule.price(self._base_price, seat)
        self._taken.add(seat)
        return Booking(self._title, seat, price)

    def free_count(self):
        """Повертає кількість вільних місць."""
        return len(self._seats) - len(self._taken)


class BookingRepository:
    """Сховище броней (вигадана сутність, GRASP: Pure Fabrication)."""

    def __init__(self):
        self._bookings = {}
        self._next_id = 1

    def save(self, booking):
        """Зберігає бронь і повертає її номер."""
        booking_id = self._next_id
        self._next_id += 1
        self._bookings[booking_id] = booking
        return booking_id

    def find(self, booking_id):
        """Повертає бронь за номером або None."""
        return self._bookings.get(booking_id)

    def count(self):
        """Повертає кількість збережених броней."""
        return len(self._bookings)


class BookingController:
    """Приймає запит на бронювання й повертає відповідь-словник.

    GRASP: Controller. SeatError перетворюється на {"ok": False, "error": ...},
    тому клієнт ніколи не бачить винятків предметної області.
    """

    def __init__(self, sessions, repository):
        """sessions — словник {назва: Session}; repository — BookingRepository."""
        self._sessions = dict(sessions)
        self._repository = repository

    def book(self, session_title, seat):
        """Бронює місце на сеансі та повертає словник-відповідь."""
        session = self._sessions.get(session_title)
        if session is None:
            return {"ok": False, "error": f"Сеансу {session_title!r} не існує"}
        try:
            booking = session.book(seat)
        except SeatError as error:
            return {"ok": False, "error": str(error)}
        booking_id = self._repository.save(booking)
        return {"ok": True, "booking_id": booking_id, "price": booking.price}


def main():
    """Демонстрація та перевірки."""
    repo = BookingRepository()
    controller = BookingController(
        {
            "Дюна": Session("Дюна", ["A1", "A2"], 100),
            "Прем'єра": Session("Прем'єра", ["V1"], 100, rule=Vip()),
        },
        repo,
    )
    assert controller.book("Дюна", "A1") == {"ok": True, "booking_id": 1, "price": 100}
    taken = controller.book("Дюна", "A1")  # зайняте місце
    assert taken["ok"] is False and "зайняте" in taken["error"]
    missing = controller.book("Дюна", "Z9")  # неіснуюче місце
    assert missing["ok"] is False and "не існує" in missing["error"]
    assert controller.book("Прем'єра", "V1")["price"] == 150.0  # правило Vip
    assert controller.book("Немає", "A1")["ok"] is False  # неіснуючий сеанс
    assert repo.count() == 2 and repo.find(1).seat == "A1"  # помилки не зберігаються
    assert repo.find(99) is None
    assert raises(SeatError, Session("Т", ["A1"], 10).book, "B2")
    print("12.10:", controller.book("Дюна", "A2"), taken)


if __name__ == "__main__":
    main()

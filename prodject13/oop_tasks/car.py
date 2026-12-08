"""Задача 1.9 — клас Car."""


def _check_number(name, value):
    """Перевіряє, що значення — число (не bool)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} має бути числом")


class Car:
    """Автомобіль із баком і витратою пального.

    Атрибути:
        brand (str): марка.
        tank_capacity (float): місткість бака, л (> 0).
        fuel (float): поточний рівень пального, л (0..tank_capacity).
        consumption (float): витрата, л на 100 км (> 0).

    Методи:
        refuel(l): заправити l літрів (не більше, ніж вміщує бак).
        drive(km): проїхати km км; повертає фактично пройдену відстань.
        range_left(): скільки км можна ще проїхати на поточному пальному.
    """

    def __init__(self, brand, tank_capacity, consumption, fuel=0):
        if not isinstance(brand, str) or not brand.strip():
            raise ValueError("Марка має бути непорожнім рядком")
        _check_number("Місткість бака", tank_capacity)
        _check_number("Витрата", consumption)
        _check_number("Рівень пального", fuel)
        if tank_capacity <= 0:
            raise ValueError("Місткість бака має бути більшою за нуль")
        if consumption <= 0:
            raise ValueError("Витрата має бути більшою за нуль")
        if not 0 <= fuel <= tank_capacity:
            raise ValueError("Рівень пального має бути в межах 0..tank_capacity")
        self.brand = brand
        self.tank_capacity = tank_capacity
        self.consumption = consumption
        self.fuel = fuel

    def refuel(self, l):
        """Заправляє l літрів, але не більше, ніж вміщує бак.

        Повертає, скільки літрів фактично додано.
        """
        _check_number("l", l)
        if l < 0:
            raise ValueError("Кількість пального не може бути від'ємною")
        added = min(l, self.tank_capacity - self.fuel)
        self.fuel += added
        return added

    def drive(self, km):
        """Їде km км; обмежено наявним пальним.

        Повертає фактично пройдену відстань.
        """
        _check_number("km", km)
        if km < 0:
            raise ValueError("Відстань не може бути від'ємною")
        driven = min(km, self.range_left())
        self.fuel = max(0, self.fuel - driven * self.consumption / 100)
        return driven

    def range_left(self):
        """Повертає запас ходу в км на поточному пальному."""
        return self.fuel / self.consumption * 100

    def __repr__(self):
        return (
            f"Car({self.brand!r}, бак {self.tank_capacity} л, "
            f"пального {self.fuel:.2f} л)"
        )

"""Задача 5.7: множинне успадкування, MRO, кооперативний super()."""


class Mover:
    """Корінь ланцюга: кінець рекурсії super().move() — порожній список."""

    def move(self):
        return []


class Flyer(Mover):
    """Вміє літати."""

    def move(self):
        return ["flies"] + super().move()


class Swimmer(Mover):
    """Вміє плавати."""

    def move(self):
        return ["swims"] + super().move()


class Walker(Mover):
    """Вміє ходити."""

    def move(self):
        return ["walks"] + super().move()


class Duck(Flyer, Swimmer, Walker):
    """Качка: MRO Duck -> Flyer -> Swimmer -> Walker -> Mover -> object."""

    def move(self):
        return super().move()


def mro_names(cls):
    """Імена класів у порядку MRO."""
    return [c.__name__ for c in cls.__mro__]

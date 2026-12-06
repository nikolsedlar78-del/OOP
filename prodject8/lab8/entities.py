"""Задача 8.8: компонентна модель: Entity, Health, Mover, Attacker."""
import math

from .validation import require_str, require_number


class Component:
    """Базовий клас компонента сутності."""


class Health(Component):
    """Здоров'я: поточне й максимальне значення."""

    def __init__(self, max_hp):
        self._max = require_number(max_hp, "max_hp", positive=True)
        self._hp = self._max

    @property
    def hp(self):
        return self._hp

    @property
    def max_hp(self):
        return self._max

    @property
    def alive(self):
        return self._hp > 0

    def take_damage(self, amount):
        """Завдає шкоди; повертає фактично завдану (hp не нижче 0)."""
        amount = require_number(amount, "amount", minimum=0)
        dealt = min(amount, self._hp)
        self._hp -= dealt
        return dealt

    def heal(self, amount):
        amount = require_number(amount, "amount", minimum=0)
        self._hp = min(self._max, self._hp + amount)


class Mover(Component):
    """Рух: позиція та максимальна швидкість (відстань за один хід)."""

    def __init__(self, speed):
        self._speed = require_number(speed, "speed", positive=True)
        self._x = 0.0
        self._y = 0.0

    @property
    def position(self):
        return (self._x, self._y)

    def move(self, dx, dy):
        """Зсув на (dx, dy); ValueError, якщо відстань більша за швидкість."""
        dx = require_number(dx, "dx")
        dy = require_number(dy, "dy")
        if math.hypot(dx, dy) > self._speed:
            raise ValueError("move exceeds speed")
        self._x += dx
        self._y += dy


class Attacker(Component):
    """Атака: шкода за удар."""

    def __init__(self, damage):
        self._damage = require_number(damage, "damage", minimum=0)

    @property
    def damage(self):
        return self._damage


class ComponentMissingError(TypeError):
    """Сутність не має потрібного компонента."""


class Entity:
    """Сутність, що складається з набору компонентів.

    Зв'язок: КОМПОЗИЦІЯ. Компоненти створюють нащадки (Orc, Tower, Rock)
    у своїх конструкторах і додають через захищений _add().
    """

    def __init__(self, name):
        self.name = require_str(name, "name")
        self._components = []

    def _add(self, component):
        if not isinstance(component, Component):
            raise TypeError("component must be a Component")
        if self.has(type(component)):
            raise ValueError(f"already has {type(component).__name__}")
        self._components.append(component)

    def get(self, component_type):
        """Компонент заданого типу або None."""
        for c in self._components:
            if isinstance(c, component_type):
                return c
        return None

    def has(self, component_type):
        return self.get(component_type) is not None


class Orc(Entity):
    """Орк: Health + Mover + Attacker."""

    def __init__(self, name="Orc", hp=100, speed=5, damage=15):
        super().__init__(name)
        self._add(Health(hp))
        self._add(Mover(speed))
        self._add(Attacker(damage))


class Tower(Entity):
    """Вежа: Health + Attacker (не рухається)."""

    def __init__(self, name="Tower", hp=500, damage=30):
        super().__init__(name)
        self._add(Health(hp))
        self._add(Attacker(damage))


class Rock(Entity):
    """Скеля: лише Health."""

    def __init__(self, name="Rock", hp=50):
        super().__init__(name)
        self._add(Health(hp))


def attack(a, b):
    """a б'є b; працює, лише якщо a має Attacker, а b — Health.

    Повертає фактично завдану шкоду; ComponentMissingError (TypeError) інакше.
    """
    if not isinstance(a, Entity) or not isinstance(b, Entity):
        raise TypeError("both arguments must be Entity instances")
    attacker = a.get(Attacker)
    if attacker is None:
        raise ComponentMissingError(f"{a.name} has no Attacker component")
    health = b.get(Health)
    if health is None:
        raise ComponentMissingError(f"{b.name} has no Health component")
    return health.take_damage(attacker.damage)

"""Задача 5.10: Item -> Weapon, Potion, Armor; Inventory."""
from .validation import require_str, require_number


class Item:
    """Предмет: назва і вага (>= 0)."""

    def __init__(self, name, weight):
        self.name = require_str(name, "name")
        self.weight = require_number(weight, "weight", minimum=0)

    def __repr__(self):
        return f"{type(self).__name__}({self.name!r})"


class Weapon(Item):
    """Зброя: шкода."""

    def __init__(self, name, weight, damage):
        super().__init__(name, weight)
        self.damage = require_number(damage, "damage", minimum=0)


class Potion(Item):
    """Зілля: лікування."""

    def __init__(self, name, weight, healing):
        super().__init__(name, weight)
        self.healing = require_number(healing, "healing", minimum=0)


class Armor(Item):
    """Броня: захист."""

    def __init__(self, name, weight, defense):
        super().__init__(name, weight)
        self.defense = require_number(defense, "defense", minimum=0)


class Inventory:
    """Інвентар предметів."""

    def __init__(self):
        self._items = []

    def add(self, item):
        if not isinstance(item, Item):
            raise TypeError("only Item instances can be added")
        self._items.append(item)

    def __len__(self):
        return len(self._items)

    def total_weight(self):
        return sum(i.weight for i in self._items)

    def of_type(self, cls):
        """Усі предмети, що є екземплярами cls (isinstance)."""
        if not isinstance(cls, type):
            raise TypeError("cls must be a class")
        return [i for i in self._items if isinstance(i, cls)]

    def strongest_weapon(self):
        """Зброя з найбільшою шкодою або None, якщо зброї немає."""
        weapons = self.of_type(Weapon)
        return max(weapons, key=lambda w: w.damage) if weapons else None

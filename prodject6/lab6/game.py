"""Задача 6.10: Character -> Warrior, Mage, Archer; battle."""
import random

from .validation import require_str, require_number


class Character:
    """Персонаж: attack() повертає шкоду за один хід."""

    def __init__(self, name):
        self.name = require_str(name, "name")

    def attack(self):
        raise NotImplementedError("subclasses must implement attack()")


class Warrior(Character):
    """Воїн: стабільна шкода strength."""

    def __init__(self, name, strength=10):
        super().__init__(name)
        self.strength = require_number(strength, "strength", minimum=0)

    def attack(self):
        return self.strength


class Mage(Character):
    """Маг: заклинання витрачає ману; без мани б'є посохом (слабко)."""

    def __init__(self, name, mana=30, spell_cost=10, spell_damage=25, staff_damage=2):
        super().__init__(name)
        self.mana = require_number(mana, "mana", minimum=0)
        self.spell_cost = require_number(spell_cost, "spell_cost", positive=True)
        self.spell_damage = require_number(spell_damage, "spell_damage", minimum=0)
        self.staff_damage = require_number(staff_damage, "staff_damage", minimum=0)

    def attack(self):
        if self.mana >= self.spell_cost:
            self.mana -= self.spell_cost
            return self.spell_damage
        return self.staff_damage


class Archer(Character):
    """Лучник: промах визначає функція-«кубик» roll() (число з [0, 1)).

    Якщо roll() < hit_chance — влучання, інакше промах (шкода 0).
    """

    def __init__(self, name, damage=8, hit_chance=0.7, roll=random.random):
        super().__init__(name)
        self.damage = require_number(damage, "damage", minimum=0)
        self.hit_chance = require_number(hit_chance, "hit_chance", minimum=0)
        if not callable(roll):
            raise TypeError("roll must be callable")
        self.roll = roll

    def attack(self):
        return self.damage if self.roll() < self.hit_chance else 0


def battle(team, hp, max_rounds=1000):
    """Скільки раундів потрібно команді, щоб знищити ворога з hp.

    У кожному раунді атакує кожен персонаж команди (стан мани змінюється).
    RuntimeError, якщо ворога не знищено за max_rounds.
    """
    team = list(team)
    if not team:
        raise ValueError("team must not be empty")
    if not all(isinstance(c, Character) for c in team):
        raise TypeError("team must contain only Character instances")
    hp = require_number(hp, "hp", minimum=0)
    rounds = 0
    while hp > 0:
        if rounds >= max_rounds:
            raise RuntimeError("enemy not defeated within max_rounds")
        hp -= sum(c.attack() for c in team)
        rounds += 1
    return rounds

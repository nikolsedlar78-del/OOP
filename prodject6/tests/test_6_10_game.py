import itertools
import pytest
from lab6.game import Character, Warrior, Mage, Archer, battle


def test_warrior_attack():
    assert Warrior("W", 12).attack() == 12


def test_mage_spells_then_staff():
    m = Mage("M", mana=20)
    assert [m.attack() for _ in range(4)] == [25, 25, 2, 2]
    assert m.mana == 0


def test_mage_mana_exactly_cost_boundary():
    m = Mage("M", mana=10)
    assert m.attack() == 25 and m.attack() == 2


def test_mage_without_mana_hits_weakly():
    m = Mage("M", mana=0)
    assert m.attack() == 2 and m.mana == 0


def test_mage_insufficient_mana_not_spent():
    m = Mage("M", mana=9)
    assert m.attack() == 2 and m.mana == 9


def test_archer_always_hits_and_always_misses():
    assert Archer("A", roll=lambda: 0.0).attack() == 8
    assert Archer("A", roll=lambda: 0.99).attack() == 0


def test_archer_hit_chance_boundary():
    assert Archer("A", hit_chance=0.5, roll=lambda: 0.5).attack() == 0
    assert Archer("A", hit_chance=0.5, roll=lambda: 0.4999).attack() == 8


def test_battle_single_warrior():
    assert battle([Warrior("W", 10)], 100) == 10
    assert battle([Warrior("W", 10)], 101) == 11


def test_battle_hp_zero_boundary():
    assert battle([Warrior("W")], 0) == 0


def test_battle_team_damage_adds_up():
    assert battle([Warrior("A", 10), Warrior("B", 5)], 31) == 3


def test_battle_with_mage_running_out_of_mana():
    m = Mage("M", mana=20)
    assert battle([m], 60) == 7   # 25, 50, 52, 54, 56, 58, 60
    assert m.mana == 0


def test_battle_with_archer_alternating_hits():
    rolls = itertools.cycle([0.1, 0.9])
    archer = Archer("A", damage=8, hit_chance=0.5, roll=lambda: next(rolls))
    assert battle([archer], 16) == 3   # hit, miss, hit


def test_battle_mixed_team():
    team = [Warrior("W", 10), Archer("A", damage=8, roll=lambda: 0.0)]
    assert battle(team, 36) == 2


def test_battle_unreachable_enemy():
    with pytest.raises(RuntimeError):
        battle([Archer("A", roll=lambda: 0.99)], 10, max_rounds=5)


def test_battle_invalid_arguments():
    with pytest.raises(ValueError):
        battle([], 10)
    with pytest.raises(ValueError):
        battle([Warrior("W")], -1)
    with pytest.raises(TypeError):
        battle([Warrior("W"), "not a character"], 10)


@pytest.mark.parametrize("obj", [Warrior("W"), Mage("M"), Archer("A")])
def test_isinstance_character(obj):
    assert isinstance(obj, Character)


def test_base_attack_not_implemented():
    with pytest.raises(NotImplementedError):
        Character("C").attack()


def test_invalid_constructor_data():
    with pytest.raises(ValueError):
        Warrior("", 10)
    with pytest.raises(ValueError):
        Warrior("W", -1)
    with pytest.raises(ValueError):
        Mage("M", mana=-1)
    with pytest.raises(TypeError):
        Archer("A", roll=5)

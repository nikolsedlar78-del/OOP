import pytest
from lab8.entities import (Entity, Health, Mover, Attacker, Orc, Tower, Rock, attack,
                           ComponentMissingError)


def test_orc_has_all_components():
    o = Orc()
    assert all(o.has(c) for c in (Health, Mover, Attacker))


def test_tower_has_health_and_attacker_only():
    t = Tower()
    assert t.has(Health) and t.has(Attacker) and not t.has(Mover)


def test_rock_has_only_health():
    r = Rock()
    assert r.has(Health) and not r.has(Attacker) and not r.has(Mover)


def test_attack_reduces_health():
    orc, rock = Orc(damage=15), Rock(hp=50)
    assert attack(orc, rock) == 15
    assert rock.get(Health).hp == 35


def test_attack_overkill_is_capped_and_target_dies():
    tower, rock = Tower(damage=30), Rock(hp=20)
    assert attack(tower, rock) == 20
    assert rock.get(Health).hp == 0 and not rock.get(Health).alive


def test_attack_already_dead_target_deals_zero():
    tower, rock = Tower(damage=30), Rock(hp=10)
    attack(tower, rock)
    assert attack(tower, rock) == 0


def test_zero_damage_attacker_boundary():
    assert attack(Orc(damage=0), Rock()) == 0


def test_attacker_without_attacker_component():
    with pytest.raises(ComponentMissingError):
        attack(Rock(), Orc())


def test_target_without_health_component():
    ghost = Entity("Ghost")
    with pytest.raises(ComponentMissingError):
        attack(Orc(), ghost)


def test_component_missing_error_is_type_error():
    assert issubclass(ComponentMissingError, TypeError)


def test_attack_rejects_non_entities():
    with pytest.raises(TypeError):
        attack("orc", Rock())
    with pytest.raises(TypeError):
        attack(Orc(), None)


def test_orcs_fight_each_other():
    a, b = Orc("A", hp=100, damage=40), Orc("B", hp=100, damage=10)
    attack(a, b)
    attack(b, a)
    assert b.get(Health).hp == 60 and a.get(Health).hp == 90


def test_get_returns_none_for_missing_component():
    assert Rock().get(Mover) is None


def test_entities_have_independent_components():
    a, b = Orc(), Orc()
    attack(Orc(), a)
    assert b.get(Health).hp == 100


def test_health_heal_is_capped():
    h = Health(100)
    h.take_damage(30)
    h.heal(50)
    assert h.hp == 100


def test_health_hp_is_read_only():
    with pytest.raises(AttributeError):
        Health(10).hp = 999


def test_mover_speed_boundary():
    m = Mover(5)
    m.move(3, 4)               # відстань рівно 5
    assert m.position == (3, 4)
    with pytest.raises(ValueError):
        m.move(4, 4)
    assert m.position == (3, 4)


def test_duplicate_component_rejected():
    with pytest.raises(ValueError):
        Orc()._add(Health(1))


def test_add_rejects_non_component():
    with pytest.raises(TypeError):
        Orc()._add("health")


@pytest.mark.parametrize("bad", [0, -1, "10", None])
def test_invalid_hp(bad):
    with pytest.raises(ValueError):
        Rock(hp=bad)


def test_negative_damage_invalid():
    with pytest.raises(ValueError):
        Attacker(-1)
    with pytest.raises(ValueError):
        Health(10).take_damage(-5)

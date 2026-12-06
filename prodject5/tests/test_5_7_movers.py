import pytest
from lab5.movers import Mover, Flyer, Swimmer, Walker, Duck, mro_names


def test_duck_move_returns_all_ways():
    assert Duck().move() == ["flies", "swims", "walks"]


def test_mro_order():
    assert mro_names(Duck) == ["Duck", "Flyer", "Swimmer", "Walker", "Mover", "object"]


def test_single_parents_move_alone():
    assert Flyer().move() == ["flies"]
    assert Swimmer().move() == ["swims"]
    assert Walker().move() == ["walks"]


def test_base_mover_empty():
    assert Mover().move() == []


def test_isinstance_all_parents():
    d = Duck()
    assert all(isinstance(d, c) for c in (Flyer, Swimmer, Walker, Mover))


def test_issubclass():
    assert issubclass(Duck, Flyer) and issubclass(Duck, Walker)


def test_flyer_is_not_swimmer():
    assert not isinstance(Flyer(), Swimmer)


def test_each_way_once():
    moves = Duck().move()
    assert len(moves) == len(set(moves)) == 3


def test_mro_attribute_matches_helper():
    assert [c.__name__ for c in Duck.__mro__] == mro_names(Duck)


def test_move_returns_new_list_each_time():
    d = Duck()
    first = d.move()
    first.append("x")
    assert d.move() == ["flies", "swims", "walks"]

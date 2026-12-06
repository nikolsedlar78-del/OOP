import pytest

from oop_tasks import Ticket


def test_first_id_is_one():
    assert Ticket("A").id == 1


def test_ids_grow_and_are_unique():
    ids = [Ticket(f"T{i}").id for i in range(5)]
    assert ids == [1, 2, 3, 4, 5]
    assert len(set(ids)) == 5


def test_created_counts_tickets():
    assert Ticket.created() == 0
    Ticket()
    Ticket()
    assert Ticket.created() == 2


def test_default_title():
    assert Ticket().title == "Без назви"


def test_id_does_not_change_later():
    t = Ticket("A")
    Ticket("B")
    assert t.id == 1


def test_reset():
    Ticket()
    Ticket.reset()
    assert Ticket.created() == 0
    assert Ticket().id == 1


def test_invalid_title():
    with pytest.raises(ValueError):
        Ticket("   ")
    with pytest.raises(TypeError):
        Ticket(5)


def test_failed_creation_does_not_consume_id():
    with pytest.raises(ValueError):
        Ticket("")
    assert Ticket.created() == 0
    assert Ticket("OK").id == 1

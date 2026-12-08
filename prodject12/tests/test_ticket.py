from oop_tasks2 import Ticket


def test_ids_are_unique_and_increasing():
    a, b, c = Ticket(), Ticket(), Ticket()
    assert b.id == a.id + 1
    assert c.id == b.id + 1


def test_created_counts_new_tickets():
    before = Ticket.created()
    Ticket()
    Ticket()
    assert Ticket.created() == before + 2


def test_created_matches_last_id():
    t = Ticket()
    assert Ticket.created() == t.id


def test_created_callable_on_instance_too():
    t = Ticket()
    assert t.created() == Ticket.created()


def test_id_is_instance_attribute():
    a, b = Ticket(), Ticket()
    assert a.id != b.id
    assert "id" in vars(a)


def test_first_id_is_positive():
    assert Ticket().id >= 1

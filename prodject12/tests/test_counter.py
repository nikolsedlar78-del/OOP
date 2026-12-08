from oop_tasks import Counter


def test_starts_from_zero():
    assert Counter().value() == 0


def test_increment():
    c = Counter()
    c.increment()
    c.increment()
    assert c.value() == 2


def test_decrement_not_below_zero():
    c = Counter()
    c.decrement()
    assert c.value() == 0


def test_decrement_after_increment():
    c = Counter()
    c.increment()
    c.increment()
    c.decrement()
    assert c.value() == 1


def test_reset():
    c = Counter()
    for _ in range(5):
        c.increment()
    c.reset()
    assert c.value() == 0


def test_objects_are_independent():
    a, b = Counter(), Counter()
    a.increment()
    a.increment()
    assert b.value() == 0

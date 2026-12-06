import pytest
from lab6.duck import Duck, Robot, Person, chorus


def test_quotes():
    assert Duck().quote() == "Quack!"
    assert Robot("R2").quote() == "R2: Beep boop"
    assert Person("Ann").quote() == "Ann: Hello!"


def test_chorus_mixed_order_preserved():
    assert chorus([Person("Ann"), Duck(), Robot("R2")]) == ["Ann: Hello!", "Quack!", "R2: Beep boop"]


def test_chorus_skips_objects_without_quote():
    assert chorus([Duck(), 42, None, "text", object(), Person("Bob")]) == ["Quack!", "Bob: Hello!"]


def test_chorus_empty():
    assert chorus([]) == []


def test_chorus_only_without_quote():
    assert chorus([1, 2, 3]) == []


def test_chorus_skips_non_callable_quote_attribute():
    class Weird:
        quote = "not callable"
    assert chorus([Weird(), Duck()]) == ["Quack!"]


def test_custom_class_without_inheritance_works():
    class Parrot:
        def quote(self):
            return "Polly wants a cracker"
    assert chorus([Parrot()]) == ["Polly wants a cracker"]


@pytest.mark.parametrize("cls", [Duck, Robot, Person])
def test_no_common_ancestor(cls):
    assert cls.__bases__ == (object,)


def test_classes_are_unrelated():
    assert not isinstance(Duck(), (Robot, Person))
    assert not isinstance(Robot("R"), (Duck, Person))


def test_chorus_accepts_generator():
    assert chorus(Duck() for _ in range(2)) == ["Quack!", "Quack!"]


@pytest.mark.parametrize("bad", ["", None, 5])
def test_invalid_robot_and_person(bad):
    with pytest.raises(ValueError):
        Robot(bad)
    with pytest.raises(ValueError):
        Person(bad)

import pytest

from oop_tasks import LightSwitch


def test_initially_off_without_switches():
    s = LightSwitch()
    assert not s.is_on()
    assert s.switches() == 0


def test_toggle_turns_on_and_off():
    s = LightSwitch()
    s.toggle()
    assert s.is_on()
    s.toggle()
    assert not s.is_on()


def test_switches_counter():
    s = LightSwitch()
    for _ in range(5):
        s.toggle()
    assert s.switches() == 5
    assert s.is_on()


def test_initial_state_on():
    s = LightSwitch(is_on=True)
    assert s.is_on()
    assert s.switches() == 0


def test_invalid_initial_state():
    with pytest.raises(TypeError):
        LightSwitch("так")


def test_objects_are_independent():
    a, b = LightSwitch(), LightSwitch()
    a.toggle()
    assert not b.is_on()
    assert b.switches() == 0

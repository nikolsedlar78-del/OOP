import pytest

from oop_tasks2 import Config


def test_get_falls_back_to_defaults():
    assert Config().get("theme") == "light"


def test_instance_value_overrides_default():
    c = Config({"theme": "dark"})
    assert c.get("theme") == "dark"
    assert c.get("language") == "uk"


def test_unknown_key():
    c = Config()
    assert c.get("nothing") is None
    assert c.get("nothing", "x") == "x"


def test_change_in_one_object_does_not_touch_another():
    a, b = Config(), Config()
    a.set("theme", "dark")
    assert a.get("theme") == "dark"
    assert b.get("theme") == "light"


def test_instance_does_not_change_class_defaults():
    Config().set("theme", "dark")
    assert Config.defaults["theme"] == "light"


def test_constructor_copies_dict():
    source = {"theme": "dark"}
    c = Config(source)
    source["theme"] = "blue"
    assert c.get("theme") == "dark"


def test_falsy_instance_value_is_not_replaced_by_default():
    assert Config({"font_size": 0}).get("font_size") == 0


def test_invalid_arguments():
    with pytest.raises(TypeError):
        Config(["theme"])
    with pytest.raises(ValueError):
        Config().set("", 1)

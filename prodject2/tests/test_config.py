import pytest

from oop_tasks import Config


@pytest.fixture(autouse=True)
def restore_defaults():
    saved = dict(Config.defaults)
    yield
    Config.defaults.clear()
    Config.defaults.update(saved)


def test_get_default_value():
    assert Config().get("theme") == "light"


def test_instance_overrides_default():
    assert Config(theme="dark").get("theme") == "dark"


def test_set_changes_only_this_instance():
    a, b = Config(), Config()
    a.set("theme", "dark")
    assert a.get("theme") == "dark"
    assert b.get("theme") == "light"


def test_instances_have_separate_dicts():
    a, b = Config(x=1), Config()
    assert a.settings is not b.settings
    assert b.get("x") is None


def test_missing_key_returns_none_or_fallback():
    c = Config()
    assert c.get("nope") is None
    assert c.get("nope", 42) == 42


def test_falsy_instance_value_is_respected():
    assert Config(debug=False, language="").get("language") == ""
    assert Config(debug=True).get("debug") is True


def test_constructor_copies_settings():
    original = {"a": 1}
    c = Config(**original)
    original["a"] = 2
    assert c.get("a") == 1


def test_class_defaults_shared_by_all_instances():
    a, b = Config(), Config()
    Config.defaults["theme"] = "blue"
    assert a.get("theme") == b.get("theme") == "blue"


def test_set_invalid_key():
    with pytest.raises(ValueError):
        Config().set("", 1)
    with pytest.raises(ValueError):
        Config().set(5, 1)

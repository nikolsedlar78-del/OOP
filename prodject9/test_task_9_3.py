import pytest
from task_9_3 import ConfigError, load_port


def test_valid_port():
    assert load_port({"port": "8080"}) == 8080
    assert load_port({"port": 80}) == 80


@pytest.mark.parametrize("p", [1, 65535])
def test_boundaries_ok(p):
    assert load_port({"port": p}) == p


@pytest.mark.parametrize("p", [0, 65536, -5])
def test_out_of_range(p):
    with pytest.raises(ConfigError) as info:
        load_port({"port": p})
    assert info.value.key == "port"
    assert info.value.__cause__ is None


def test_missing_key_cause():
    with pytest.raises(ConfigError) as info:
        load_port({})
    assert isinstance(info.value.__cause__, KeyError)


def test_value_error_cause():
    with pytest.raises(ConfigError) as info:
        load_port({"port": "abc"})
    assert isinstance(info.value.__cause__, ValueError)


def test_type_error_cause():
    with pytest.raises(ConfigError) as info:
        load_port({"port": None})
    assert isinstance(info.value.__cause__, TypeError)

"""Запускає main() кожної GRASP-задачі (у них перевірки через assert)."""

import importlib

import pytest

MODULES = [f"task_12_{n}" for n in range(1, 11)]


@pytest.mark.parametrize("name", MODULES)
def test_task_checks_pass(name):
    importlib.import_module(f"grasp.{name}").main()


def test_each_task_has_at_least_three_asserts():
    import inspect

    for name in MODULES:
        module = importlib.import_module(f"grasp.{name}")
        assert inspect.getsource(module.main).count("assert ") >= 3, name


def test_every_task_documents_its_grasp_principle():
    for name in MODULES:
        module = importlib.import_module(f"grasp.{name}")
        classes = [
            obj for obj in vars(module).values()
            if isinstance(obj, type) and obj.__module__ == module.__name__
        ]
        assert any("GRASP" in (cls.__doc__ or "") for cls in classes), name

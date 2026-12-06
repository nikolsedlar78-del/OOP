"""Скидає стан атрибутів класу перед кожним тестом."""

import pytest

from oop_tasks import Employee, Ticket, Registry


@pytest.fixture(autouse=True)
def reset_class_state():
    Employee.count = 0
    Ticket.reset()
    Registry.clear()
    yield

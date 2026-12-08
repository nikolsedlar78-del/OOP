"""Частина 2: конструктор зі значеннями за замовчуванням, атрибути класу,
@classmethod і @staticmethod."""

from .config import Config
from .date import Date
from .employee import Employee
from .math_utils import MathUtils
from .money import Money
from .person import Person
from .pizza import Pizza
from .registry import Registry
from .temperature import Temperature
from .ticket import Ticket

__all__ = [
    "Config",
    "Date",
    "Employee",
    "MathUtils",
    "Money",
    "Person",
    "Pizza",
    "Registry",
    "Temperature",
    "Ticket",
]

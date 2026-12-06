"""Лабораторна 2: конструктори за замовчуванням, атрибути класу, classmethod і staticmethod."""

from .employee import Employee
from .temperature import Temperature
from .date import Date
from .math_utils import MathUtils
from .config import Config
from .ticket import Ticket
from .money import Money
from .person import Person
from .pizza import Pizza
from .registry import Registry

__all__ = ["Employee", "Temperature", "Date", "MathUtils", "Config",
           "Ticket", "Money", "Person", "Pizza", "Registry"]

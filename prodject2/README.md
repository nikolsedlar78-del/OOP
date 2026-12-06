# Лабораторна 2 — ООП у Python: конструктори за замовчуванням, атрибути класу, `@classmethod`, `@staticmethod`

Десять класів, демонстрація та тести на `pytest`.

## Структура

```
oop-classes-lab2/
├── oop_tasks/          # по одному модулю на клас
│   ├── employee.py     # 2.1  Employee    — значення за замовчуванням, лічильник count
│   ├── temperature.py  # 2.2  Temperature — from_fahrenheit, from_kelvin, is_valid
│   ├── date.py         # 2.3  Date        — from_string, is_leap, days_in_month
│   ├── math_utils.py   # 2.4  MathUtils   — лише статичні методи
│   ├── config.py       # 2.5  Config      — defaults на рівні класу + налаштування екземпляра
│   ├── ticket.py       # 2.6  Ticket      — унікальний зростаючий id, Ticket.created()
│   ├── money.py        # 2.7  Money       — копійки, from_float, from_string, __str__
│   ├── person.py       # 2.8  Person      — from_full_name, full_name, initials
│   ├── pizza.py        # 2.9  Pizza       — ланцюжок add(), price(), без спільного списку
│   └── registry.py     # 2.10 Registry    — all, find, clear
├── tests/              # по одному файлу на клас (+ conftest.py)
├── demo.py             # демонстрація для 2–3 об'єктів кожного класу
├── pytest.ini
└── .gitignore
```

## Запуск

```bash
pip install pytest
python demo.py
python -m pytest -v
```

## Рішення, які варто знати

- Усі екземплярні атрибути створюються в `__init__`; атрибути класу (`Employee.count`,
  `Ticket._next_id`, `Config.defaults`, `Registry._instances`, `Pizza.BASE_PRICES`) задані
  на рівні класу, бо цього вимагає завдання.
- У `Pizza` аргумент `toppings=None` замінюється на новий список — тому об'єкти не ділять добавки.
- `Config.get(key, fallback=None)`: значення екземпляра → `Config.defaults` → `fallback`.
- `Money` зберігає цілі копійки; `from_float` округлює через `Decimal` (1.005 → 1.01 грн).
- `Registry.find(name)` повертає перший збіг або `None`.
- `tests/conftest.py` скидає `Employee.count`, `Ticket` і `Registry` перед кожним тестом.
- Некоректний тип — `TypeError`, некоректне значення — `ValueError`.

# Лабораторна 5. Ієрархії класів, `super()` і перевизначення методів

Python 3.10+, тести — `pytest`.

## Структура

| Задача | Модуль | Тести |
|---|---|---|
| 5.1 Animal → Dog, Cat, Cow | `lab5/animals.py` | `tests/test_5_1_animals.py` |
| 5.2 Vehicle → Car, Bike, Truck | `lab5/vehicles.py` | `tests/test_5_2_vehicles.py` |
| 5.3 Employee → Manager, Developer, `total_payroll` | `lab5/employees.py` | `tests/test_5_3_employees.py` |
| 5.4 Shape → Rectangle → Square | `lab5/shapes.py` | `tests/test_5_4_shapes.py` |
| 5.5 Account → SavingsAccount, CheckingAccount | `lab5/accounts.py` | `tests/test_5_5_accounts.py` |
| 5.6 Person → Student, Teacher | `lab5/people.py` | `tests/test_5_6_people.py` |
| 5.7 Flyer, Swimmer, Walker → Duck (MRO) | `lab5/movers.py` | `tests/test_5_7_movers.py` |
| 5.8 ReprMixin, EqMixin → Point, Book | `lab5/mixins.py` | `tests/test_5_8_mixins.py` |
| 5.9 Stack → LimitedStack, CountingStack | `lab5/stacks.py` | `tests/test_5_9_stacks.py` |
| 5.10 Item → Weapon, Potion, Armor; Inventory | `lab5/game.py` | `tests/test_5_10_game.py` |

## Запуск

```
pip install -r requirements.txt
python -m pytest -v
python demo.py
```

## Рішення, варті уваги

- Базові класи без змістовної реалізації (`Animal.speak`, `Vehicle.wheels`, `Shape.area`) кидають `NotImplementedError`.
- Некоректні дані дають `ValueError` (перевірки в `lab5/validation.py`); `bool` не вважається числом.
- 5.5: `CheckingAccount.withdraw` для суми в межах балансу викликає `super().withdraw()`, а в межах овердрафту сам зменшує баланс. Помилка — `InsufficientFundsError` (нащадок `ValueError`).
- 5.7: щоб `super()` працював по ланцюжку, є спільний предок `Mover` із `move() -> []`. Кожен клас додає свій спосіб на початок списку. MRO: `Duck → Flyer → Swimmer → Walker → Mover → object`.
- 5.8: `EqMixin` порівнює класи точно (`type(self) is type(other)`), `__hash__` узгоджено з `__eq__`.
- 5.9: `CountingStack.push_count` рахує кожен виклик `push`. `LimitedStack` кидає `StackFullError`.
- 5.10: `Inventory.of_type(cls)` працює через `isinstance`, тому `of_type(Item)` повертає все. `strongest_weapon()` повертає `None`, якщо зброї немає.

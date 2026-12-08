# Класи на Python: прості класи, класові атрибути, GRASP і патерни

Навчальний проєкт із чотирьох частин: класи за словесним описом, демонстрація їхньої роботи
та тести. Кожен клас має конструктор, docstring і перевірку некоректних даних
(`TypeError` / `ValueError`).

## Структура

```
oop_tasks/    # частина 1: прості класи (задачі 1.1–1.10)
oop_tasks2/   # частина 2: атрибути класу, classmethod, staticmethod (2.1–2.10)
grasp/        # розділ 12: принципи GRASP (12.1–12.10)
patterns/     # розділ 13: патерни проєктування (13.1–13.10)
tests/        # pytest-тести
demo.py          # демо частини 1
demo2.py         # демо частини 2
demo_grasp.py    # демо розділу 12
demo_patterns.py # демо розділу 13
pytest.ini
```

## Запуск

Потрібен Python 3.8+.

```bash
python demo.py
python demo2.py
python demo_grasp.py
python demo_patterns.py

pip install pytest
python -m pytest
```

## Частина 1 — прості класи (`oop_tasks/`)

| №    | Клас          | Методи                                                       |
|------|---------------|--------------------------------------------------------------|
| 1.1  | `Point`       | `distance_to`, `move`, `is_origin`                           |
| 1.2  | `Rectangle`   | `area`, `perimeter`, `is_square`                             |
| 1.3  | `Counter`     | `increment`, `decrement`, `reset`, `value`                   |
| 1.4  | `Book`        | `read`, `progress`, `is_finished`                            |
| 1.5  | `Student`     | `add_grade`, `average`, `best`, `has_debt`                   |
| 1.6  | `LightSwitch` | `toggle`, `is_on`, `switches`                                |
| 1.7  | `Stack`       | `push`, `pop`, `peek`, `size`, `is_empty`                    |
| 1.8  | `Product`     | `final_price`, `set_discount`, `total`                       |
| 1.9  | `Car`         | `refuel`, `drive`, `range_left`                              |
| 1.10 | `Library`     | `add`, `find`, `total_pages`, `longest` (використовує `Book`) |

## Частина 2 — атрибути класу, `@classmethod`, `@staticmethod` (`oop_tasks2/`)

| №    | Клас          | Що показує                                                          |
|------|---------------|---------------------------------------------------------------------|
| 2.1  | `Employee`    | атрибут класу `count`, значення за замовчуванням, `raise_salary`    |
| 2.2  | `Temperature` | `from_fahrenheit`, `from_kelvin`, `to_fahrenheit`, `is_valid`       |
| 2.3  | `Date`        | `from_string`, `is_leap`, `days_in_month`                           |
| 2.4  | `MathUtils`   | лише статичні методи: `gcd`, `is_prime`, `factorial`, `fibonacci`   |
| 2.5  | `Config`      | `defaults` на рівні класу + власні налаштування екземпляра          |
| 2.6  | `Ticket`      | унікальний `id` через атрибут класу, `Ticket.created()`             |
| 2.7  | `Money`       | копійки, `from_float`, `from_string`, `to_float`, `__str__`         |
| 2.8  | `Person`      | `from_full_name`, `full_name`, `initials`                           |
| 2.9  | `Pizza`       | ланцюжок `add(...).add(...)`, окремий список добавок у кожного      |
| 2.10 | `Registry`    | список екземплярів на рівні класу: `all`, `find`, `clear`           |

## Розділ 12 — GRASP (`grasp/`)

Кожен модуль `task_12_N.py` містить класи, де в docstring записано, який принцип застосовано
і чому, та функцію `main()` з перевірками через `assert`.

| №     | Принцип              | Ідея                                                                     |
|-------|----------------------|--------------------------------------------------------------------------|
| 12.1  | Information Expert   | `OrderLine.subtotal()`, `Order.total()`; ціна не виходить із `Product`   |
| 12.2  | Creator              | `Course.enroll()` сам створює `Enrollment`                               |
| 12.3  | Controller           | `TodoController.handle()` між тонким UI та моделлю `TodoList`            |
| 12.4  | Low Coupling         | `Shipping` знає лише `city_name()`, а не `Address`/`City`                |
| 12.5  | High Cohesion        | `Helper` розбито на `Stats`, `TextTools`, `Calendar`                     |
| 12.6  | Polymorphism         | `total()` без `if` за типом; `Group` додано без змін `total`             |
| 12.7  | Pure Fabrication     | `InvoiceRepository` зберігає рахунки, `Invoice` цього не вміє            |
| 12.8  | Indirection          | `ChatRoom` між `ChatUser`-ами                                            |
| 12.9  | Protected Variations | `Money.convert` залежить від `RateProvider` (`FixedRates`, `CachedRates`) |
| 12.10 | Кілька (таблиця)     | кінотеатр: `Session`, `PriceRule`, `Booking`, `BookingRepository`, `BookingController` |

## Розділ 13 — патерни проєктування (`patterns/`)

Клієнтський код залежить від абстракцій (`ABC`), у docstring кожного класу названо патерн, а
`main()` кожного модуля показує розширення без зміни наявного коду (новий вид, стратегія,
підписник, команда, стан тощо).

| №     | Патерн    | Ідея                                                                        |
|-------|-----------|-----------------------------------------------------------------------------|
| 13.1  | Singleton | `AppConfig` — один об'єкт на всю програму, `reset()` для тестів              |
| 13.2  | Factory   | `ShapeFactory` з реєстром: `register` / `create`, новий вид без змін фабрики |
| 13.3  | Builder   | `PizzaBuilder` + `PizzaDirector`; `build()` повертає незмінну `Pizza`        |
| 13.4  | Adapter   | `LegacySensor` → `TemperatureSensor`, `OldLogger` → `Logger`                 |
| 13.5  | Decorator | `Milk`, `Sugar`, `Caramel` поверх `Espresso` / `Tea`, довільний порядок      |
| 13.6  | Strategy  | `Sorter` + `Bubble` / `Insertion` / `MergeSort` + `ComparisonCounter`        |
| 13.7  | Observer  | `Stock` → `PriceLogger`, `AlertObserver`; `attach` / `detach`                |
| 13.8  | Command   | `InsertCommand`, `DeleteCommand`, `History` з `undo` / `redo`                |
| 13.9  | State     | замовлення `New → Paid → Shipped → Delivered`, `InvalidTransition`           |
| 13.10 | Комбінація| магазин: Factory + Observer + Strategy + Decorator + Command                |

## Прийняті рішення

- Частина 1: `Student.average()` і `best()` повертають `None` без оцінок; `Stack.pop()` і
  `peek()` — `None` для порожнього стека; `Library.find()` не враховує регістр.
- 2.3: `Date` — власна реалізація за григоріанським календарем (без `datetime`).
- 2.7: `Money` не приймає від'ємні суми; `from_float` округлює до копійки
  (`ROUND_HALF_UP`), щоб уникнути похибок дробових чисел.
- 2.10: `Registry.find()` повертає перший збіг або `None`.
- 12.6: знижки трактуються як частка ціни, яку платить пасажир: `Child` — 50 %, `Senior` — 70 %,
  `Group(size)` — `size × ціна × 0,9`.
- 12.7: у `Invoice` лише читання `number` і `amount`, бо їх потребує сховище.
- 13.6: стратегії стабільні й не змінюють вхідний список; порівняння йдуть через `less(a, b)`,
  тому `ComparisonCounter` обгортає будь-яку стратегію.
- 13.7: підписники не отримують сповіщення, якщо ціна не змінилася; сповіщення про поріг — лише
  при ціні строго вищій за поріг.
- 13.8: `InsertCommand` і `DeleteCommand` не приймають порожній текст і довжину 0; невдала
  команда в історію не потрапляє.
- 13.10: ПДВ — книга 9 %, електроніка 20 %; `GiftWrap` не додає плату за пакування до порожнього кошика.
- `bool` не приймається як число (`True` — не координата і не оцінка).

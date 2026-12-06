# Прості класи на Python

Навчальний проєкт: 10 невеликих класів за словесним описом, демонстрація їхньої роботи та тести.

Кожен клас має конструктор, щонайменше 2 методи, docstring і перевірку некоректних даних
(`TypeError` / `ValueError`).

## Задачі

| №    | Клас          | Файл                        | Методи                                                       |
|------|---------------|-----------------------------|--------------------------------------------------------------|
| 1.1  | `Point`       | `oop_tasks/point.py`        | `distance_to`, `move`, `is_origin`                           |
| 1.2  | `Rectangle`   | `oop_tasks/rectangle.py`    | `area`, `perimeter`, `is_square`                             |
| 1.3  | `Counter`     | `oop_tasks/counter.py`      | `increment`, `decrement`, `reset`, `value`                   |
| 1.4  | `Book`        | `oop_tasks/book.py`         | `read`, `progress`, `is_finished`                            |
| 1.5  | `Student`     | `oop_tasks/student.py`      | `add_grade`, `average`, `best`, `has_debt`                   |
| 1.6  | `LightSwitch` | `oop_tasks/light_switch.py` | `toggle`, `is_on`, `switches`                                |
| 1.7  | `Stack`       | `oop_tasks/stack.py`        | `push`, `pop`, `peek`, `size`, `is_empty`                    |
| 1.8  | `Product`     | `oop_tasks/product.py`      | `final_price`, `set_discount`, `total`                       |
| 1.9  | `Car`         | `oop_tasks/car.py`          | `refuel`, `drive`, `range_left`                              |
| 1.10 | `Library`     | `oop_tasks/library.py`      | `add`, `find`, `total_pages`, `longest` (використовує `Book`) |

## Структура

```
oop_tasks/   # класи (по одному модулю на клас)
tests/       # pytest-тести (по одному файлу на клас)
demo.py      # демонстрація: 2–3 незалежні об'єкти для кожного класу
pytest.ini
```

## Запуск

Потрібен Python 3.8+.

```bash
# демонстрація
python demo.py

# тести
pip install pytest
pytest
```

## Прийняті рішення

- `Student.average()` і `best()` повертають `None`, якщо оцінок немає.
- `Stack.pop()` і `peek()` повертають `None` для порожнього стека.
- `Book.read(n)` повертає, скільки сторінок фактично прочитано.
- `Car.refuel(l)` повертає, скільки літрів фактично залито; `Car.drive(km)` — скільки км фактично проїхано.
- `Library.find(author)` не враховує регістр.
- `bool` не приймається як число (`True` — не координата і не оцінка).

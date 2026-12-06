# Лабораторна 8. Композиція та агрегація

Python 3.10+, тести — `pytest`.

## Структура та тип зв'язку

| Задача | Зв'язок | Модуль | Тести |
|---|---|---|---|
| 8.1 Car → Engine | композиція | `lab8/car.py` | `tests/test_8_1_car.py` |
| 8.2 Computer → CPU, RAM, Disk | композиція | `lab8/computer.py` | `tests/test_8_2_computer.py` |
| 8.3 Library, Book, Reader | агрегація | `lab8/library.py` | `tests/test_8_3_library.py` |
| 8.4 Employee ↔ Team | агрегація «багато до багатьох» | `lab8/teams.py` | `tests/test_8_4_teams.py` |
| 8.5 Order → OrderLine | композиція (Product — агрегація) | `lab8/orders.py` | `tests/test_8_5_orders.py` |
| 8.6 Stack → list | композиція + делегування | `lab8/stack.py` | `tests/test_8_6_stack.py` |
| 8.7 Transport, Notifier | агрегація (DI) | `lab8/notifications.py` | `tests/test_8_7_notifications.py` |
| 8.8 Entity → Health, Mover, Attacker | композиція | `lab8/entities.py` | `tests/test_8_8_entities.py` |
| 8.9 Folder → File, Folder | рекурсивна композиція | `lab8/filesystem.py` | `tests/test_8_9_filesystem.py` |
| 8.10 Playlist → Song | агрегація | `lab8/playlist.py` | `tests/test_8_10_playlist.py` |

Тип зв'язку також указано в docstring кожного класу.

## Запуск

```
pip install -r requirements.txt
python -m pytest -v
python demo.py
```

## Як виконано вимоги

- **Частини створює «ціле» (композиція):** `Car` створює `Engine`, `Computer` будує частини зі словників-специфікацій, `Order` створює `OrderLine`, конструктори `Orc`/`Tower`/`Rock` створюють свої компоненти, `Folder.add_file()`/`add_folder()` створюють вкладені вузли (чужі вузли додати неможливо).
- **Захист внутрішнього стану:** частини не віддаються назовні (`Car` не має `engine`, `Computer` не має доступу до частин), колекції повертаються як кортежі (`Order.lines()`, `Team.members()`, `Library.books()`), значення-об'єкти незмінні (`OrderLine`, `Product`, `Part`, `File`), поля лише для читання зроблено через `property`.
- **Агрегація:** `Library`, `Team`, `Playlist` і `Notifier` лише посилаються на об'єкти, створені ззовні. Тест 8.3 доводить, що книги живуть після знищення бібліотеки (`weakref` + `gc.collect()`).
- 8.4: `add_member`/`remove_member` оновлюють обидва боки через службові `_attach`/`_detach`. Дублікати й видалення не-учасника дають `ValueError`.
- 8.5: однакові товари об'єднуються за рівністю `Product` (назва + ціна); товари з однією назвою, але різною ціною — окремі рядки.
- 8.6: `Stack` не успадковує `list`; тест перевіряє, що публічний інтерфейс — рівно `push`, `pop`, `peek`, `size`, `is_empty`.
- 8.7: `SmtpTransport` приймає фабрику з'єднання (`smtp_factory`), тому тестується без мережі; `FakeTransport.sent` — кортеж-знімок.
- 8.8: `attack` кидає `ComponentMissingError` (нащадок `TypeError`), якщо в нападника немає `Attacker` або в цілі немає `Health`.
- 8.9: `find()` повертає шлях першого збігу в глибину за порядком додавання; шукає і файли, і папки.
- 8.10: `shallow_copy()` має новий список, але ті самі `Song`; `deep_copy()` копіює й пісні (тест доводить різницю).

# Лабораторна 6. Поліморфізм: робота з різнотипними об'єктами через спільний інтерфейс

Python 3.10+, тести — `pytest`.

## Структура

| Задача | Модуль | Тести |
|---|---|---|
| 6.1 Shape → Circle, Rectangle, Triangle; `total_area`, `largest`, `sort_by_area` | `lab6/shapes.py` | `tests/test_6_1_shapes.py` |
| 6.2 Notifier → Email/Sms/Push; `broadcast` | `lab6/notifiers.py` | `tests/test_6_2_notifiers.py` |
| 6.3 Duck typing: Duck, Robot, Person; `chorus` | `lab6/duck.py` | `tests/test_6_3_duck.py` |
| 6.4 Card, PayPal, Crypto; `cheapest` | `lab6/payments.py` | `tests/test_6_4_payments.py` |
| 6.5 TextFormatter-и і `Pipeline` | `lab6/formatters.py` | `tests/test_6_5_formatters.py` |
| 6.6 `describe` (singledispatch), `Calculator` | `lab6/dispatch.py` | `tests/test_6_6_dispatch.py` |
| 6.7 Media → Song, Podcast, Video; `MediaQueue` | `lab6/media.py` | `tests/test_6_7_media.py` |
| 6.8 `largest(items, key)`, `TypedList` | `lab6/generics.py` | `tests/test_6_8_generics.py` |
| 6.9 Document → PlainText, Markdown, Html | `lab6/documents.py` | `tests/test_6_9_documents.py` |
| 6.10 Character → Warrior, Mage, Archer; `battle` | `lab6/game.py` | `tests/test_6_10_game.py` |

## Запуск

```
pip install -r requirements.txt
python -m pytest -v
python demo.py
```

## Рішення, варті уваги

- Клієнтські функції (`total_area`, `broadcast`, `battle`…) не перевіряють `type(x) == ...`, лише викликають спільний метод.
- 6.1: `largest([])` кидає `ValueError`, `total_area([])` дає 0. Вироджений трикутник (`a + b <= c`) — `ValueError`.
- 6.2: `Notifier.send()` перевіряє дані й викликає хук `_deliver()` (шаблонний метод). SMS обрізає текст до 20 символів.
- 6.3: `chorus` бере `getattr(obj, "quote")` і пропускає все, що не викликається.
- 6.4: `pay()` повертає `(списано, комісія)`, комісія округлюється до копійок. `cheapest` при рівності комісій повертає перший метод.
- 6.5: `CensorFormatter` замінює лише цілі слова без урахування регістру. Порядок у `Pipeline` важливий (є тест).
- 6.6: `bool` зареєстровано окремо від `int`, щоб `describe(True)` не видавало "integer". `Calculator.add` не змішує числа й рядки (`TypeError`), без аргументів повертає 0.
- 6.8: `largest` використовує лише `<`, тому працює з класами, що мають тільки `__lt__`. `TypedList` перевіряє через `isinstance` (підкласи приймаються, `int` у `TypedList(float)` — ні).
- 6.9: елементи документа (`Heading`, `Paragraph`, `BulletList`) викликають метод рендерера через `accept()` (візитор), тому типи не перевіряються вручну. HTML екранується.
- 6.10: «кубик» лучника — функція `roll()` з [0, 1); влучання, якщо `roll() < hit_chance`. `battle` змінює ману магів і кидає `RuntimeError`, якщо ворога не знищено за `max_rounds`.

"""Демонстрація розділу 12 (GRASP). Запуск: python demo_grasp.py"""

import importlib

for n in range(1, 11):
    importlib.import_module(f"grasp.task_12_{n}").main()
print("\nУсі перевірки пройдено.")

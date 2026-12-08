"""Демонстрація розділу 13 (патерни проєктування). Запуск: python demo_patterns.py"""

import importlib

for n in range(1, 11):
    importlib.import_module(f"patterns.task_13_{n}").main()
print("\nУсі демонстрації виконано.")

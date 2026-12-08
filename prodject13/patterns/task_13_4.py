"""Задача 13.4 — патерн Adapter."""

from abc import ABC, abstractmethod


# ---- Сторонні класи (змінювати не можна) ----------------------------------
class LegacySensor:
    """Старий датчик, що віддає температуру у градусах Фаренгейта."""

    def __init__(self, fahrenheit):
        self._fahrenheit = fahrenheit

    def read_fahrenheit(self):
        return self._fahrenheit


class OldLogger:
    """Старий логер: пише рядки виду (рівень, текст)."""

    def __init__(self):
        self.lines = []

    def write_line(self, level, text):
        self.lines.append((level, text))


# ---- Цільові інтерфейси, які очікує клієнтський код -------------------------
class TemperatureSensor(ABC):
    """Цільовий інтерфейс датчика."""

    @abstractmethod
    def celsius(self):
        """Повертає температуру в градусах Цельсія."""


class Logger(ABC):
    """Цільовий інтерфейс логера."""

    @abstractmethod
    def log(self, msg):
        """Записує повідомлення."""


# ---- Адаптери ---------------------------------------------------------------
class LegacySensorAdapter(TemperatureSensor):
    """Адаптує LegacySensor до TemperatureSensor (патерн Adapter)."""

    def __init__(self, legacy):
        if not hasattr(legacy, "read_fahrenheit"):
            raise TypeError("Очікується об'єкт з методом read_fahrenheit()")
        self._legacy = legacy

    def celsius(self):
        return (self._legacy.read_fahrenheit() - 32) * 5 / 9


class OldLoggerAdapter(Logger):
    """Адаптує OldLogger до Logger: log(msg) -> write_line(level, msg)."""

    def __init__(self, old_logger, level="INFO"):
        if not hasattr(old_logger, "write_line"):
            raise TypeError("Очікується об'єкт з методом write_line()")
        self._old = old_logger
        self._level = level

    def log(self, msg):
        if not isinstance(msg, str):
            raise TypeError("Повідомлення має бути рядком")
        self._old.write_line(self._level, msg)


def report(sensor, logger):
    """Клієнтський код: залежить лише від TemperatureSensor і Logger."""
    value = sensor.celsius()
    logger.log(f"Температура: {value:.1f} °C")
    return value


def main():
    """Демонстрація, зокрема новий датчик без зміни клієнта."""
    old_log = OldLogger()
    logger = OldLoggerAdapter(old_log)
    report(LegacySensorAdapter(LegacySensor(98.6)), logger)
    print("13.4:", old_log.lines)

    class KelvinSensorAdapter(TemperatureSensor):  # ще один адаптер, report() не змінюється
        def __init__(self, kelvin):
            self._k = kelvin

        def celsius(self):
            return self._k - 273.15

    assert report(KelvinSensorAdapter(273.15), logger) == 0
    assert len(old_log.lines) == 2


if __name__ == "__main__":
    main()

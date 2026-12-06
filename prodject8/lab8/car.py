"""Задача 8.1: Car і Engine."""
from .validation import require_str, require_number


class Engine:
    """Двигун із потужністю та станом (запущений / зупинений).

    Зв'язок: КОМПОЗИЦІЯ — двигун є частиною Car і створюється самим Car.
    """

    def __init__(self, power):
        self._power = require_number(power, "power", positive=True)
        self._running = False

    @property
    def power(self):
        """Потужність, к. с."""
        return self._power

    @property
    def running(self):
        """True, якщо двигун запущено."""
        return self._running

    def start(self):
        self._running = True

    def stop(self):
        self._running = False


class Car:
    """Автомобіль із двигуном і лічильником пробігу.

    Зв'язок: КОМПОЗИЦІЯ з Engine. Двигун створюється всередині Car,
    ззовні недоступний; start()/stop() делегуються йому.
    """

    def __init__(self, model, power):
        self.model = require_str(model, "model")
        self._engine = Engine(power)
        self._mileage = 0

    def start(self):
        self._engine.start()

    def stop(self):
        self._engine.stop()

    @property
    def engine_running(self):
        return self._engine.running

    @property
    def engine_power(self):
        return self._engine.power

    @property
    def mileage(self):
        """Пробіг, км (лише для читання)."""
        return self._mileage

    def drive(self, km):
        """Їде km км; RuntimeError, якщо двигун не запущено. Повертає пробіг."""
        km = require_number(km, "km", minimum=0)
        if not self._engine.running:
            raise RuntimeError("engine is not running")
        self._mileage += km
        return self._mileage

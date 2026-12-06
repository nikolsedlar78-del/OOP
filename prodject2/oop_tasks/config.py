"""Задача 2.5 — клас Config."""


class Config:
    """Налаштування: значення екземпляра перекривають значення класу ``defaults``."""

    defaults = {"theme": "light", "language": "uk", "debug": False}

    def __init__(self, **settings):
        """Створює конфігурацію з власними налаштуваннями (копіюються у словник екземпляра)."""
        self.settings = dict(settings)

    def get(self, key, fallback=None):
        """Повертає значення з екземпляра, інакше з ``defaults``, інакше ``fallback``."""
        if key in self.settings:
            return self.settings[key]
        return self.defaults.get(key, fallback)

    def set(self, key, value):
        """Задає налаштування лише для цього екземпляра."""
        if not isinstance(key, str) or not key:
            raise ValueError("Ключ має бути непорожнім рядком")
        self.settings[key] = value

    def __repr__(self):
        return f"Config({self.settings})"

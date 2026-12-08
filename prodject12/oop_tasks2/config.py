"""Задача 2.5 — клас Config."""


class Config:
    """Налаштування: спільні значення за замовчуванням + власні в екземпляра.

    Атрибут класу:
        defaults (dict): значення за замовчуванням, спільні для всіх об'єктів.
            Екземпляри його не змінюють.

    Атрибути екземпляра:
        settings (dict): власні налаштування саме цього об'єкта.

    Методи:
        get(key, default=None): значення екземпляра, інакше з defaults,
            інакше default.
        set(key, value): задати власне значення цього екземпляра.
    """

    defaults = {"theme": "light", "language": "uk", "font_size": 14}

    def __init__(self, settings=None):
        """Створює конфіг; settings копіюється, тож об'єкти незалежні."""
        if settings is None:
            settings = {}
        if not isinstance(settings, dict):
            raise TypeError("settings має бути словником")
        self.settings = dict(settings)

    def get(self, key, default=None):
        """Повертає значення з екземпляра, або з defaults, або default."""
        if key in self.settings:
            return self.settings[key]
        return Config.defaults.get(key, default)

    def set(self, key, value):
        """Задає значення лише для цього екземпляра."""
        if not isinstance(key, str) or not key:
            raise ValueError("Ключ має бути непорожнім рядком")
        self.settings[key] = value

    def __repr__(self):
        return f"Config({self.settings})"

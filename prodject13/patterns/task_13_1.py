"""Задача 13.1 — патерн Singleton."""

import threading


class AppConfig:
    """Єдиний об'єкт налаштувань застосунку (патерн Singleton).

    Скільки б разів не викликали AppConfig(), повертається той самий
    екземпляр, тож будь-яка частина програми бачить однакові налаштування.
    Створення захищене блокуванням, тому безпечне й для потоків.

    Клієнти залежать лише від методів set/get, а не від способу, у який
    гарантується єдиність. Нові модулі просто викликають AppConfig().
    """

    _instance = None
    _lock = threading.Lock()

    def __new__(cls):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:  # повторна перевірка під блокуванням
                    instance = super().__new__(cls)
                    instance._data = {}
                    cls._instance = instance
        return cls._instance

    def set(self, key, value):
        """Задає налаштування key = value."""
        if not isinstance(key, str) or not key.strip():
            raise ValueError("Ключ має бути непорожнім рядком")
        self._data[key] = value

    def get(self, key, default=None):
        """Повертає налаштування або default, якщо його немає."""
        return self._data.get(key, default)

    @classmethod
    def reset(cls):
        """Очищає всі налаштування (потрібно для ізоляції тестів)."""
        cls()._data.clear()


def main():
    """Демонстрація."""
    AppConfig.reset()
    first, second = AppConfig(), AppConfig()
    first.set("theme", "dark")
    assert first is second
    assert second.get("theme") == "dark"  # той самий об'єкт, ті самі дані
    assert second.get("language", "uk") == "uk"  # значення за замовчуванням
    print(f"13.1: first is second -> {first is second}; theme = {second.get('theme')}")
    AppConfig.reset()
    assert first.get("theme") is None


if __name__ == "__main__":
    main()

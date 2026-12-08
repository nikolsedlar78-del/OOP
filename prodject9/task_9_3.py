"""Задача 9.3: перетворення винятків через raise ... from."""


class ConfigError(Exception):
    """Помилка конфігурації.

    Атрибути:
        message: опис помилки.
        key: ключ конфігурації, якого стосується помилка.
    """

    def __init__(self, message, key=None):
        self.message = message
        self.key = key
        super().__init__(message)


def load_port(config):
    """Повертає порт із config['port'] як int у діапазоні 1..65535.

    KeyError і ValueError (а також TypeError) перетворюються на ConfigError
    із збереженням причини (__cause__).
    """
    try:
        port = int(config["port"])
    except KeyError as e:
        raise ConfigError("відсутній ключ 'port'", key="port") from e
    except (ValueError, TypeError) as e:
        raise ConfigError(f"некоректний порт: {config['port']!r}", key="port") from e
    if not 1 <= port <= 65535:
        raise ConfigError(f"порт поза діапазоном 1..65535: {port}", key="port")
    return port

"""Задача 9.2: валідація користувача."""


class ValidationError(Exception):
    """Помилка валідації.

    Атрибути:
        field: назва проблемного поля.
        message: опис проблеми.
    """

    def __init__(self, field, message):
        self.field = field
        self.message = message
        super().__init__(f"{field}: {message}")


def _problems(data):
    """Повертає список ValidationError для всіх проблемних полів (за порядком)."""
    errors = []
    name = data.get("name")
    if not isinstance(name, str) or not name.strip():
        errors.append(ValidationError("name", "ім'я не може бути порожнім"))
    age = data.get("age")
    if isinstance(age, bool) or not isinstance(age, int) or not 0 <= age <= 150:
        errors.append(ValidationError("age", "вік має бути цілим числом у діапазоні 0..150"))
    email = data.get("email")
    if not isinstance(email, str) or "@" not in email:
        errors.append(ValidationError("email", "email має містити '@'"))
    return errors


def validate_user(data):
    """Перевіряє дані; кидає ValidationError на першому проблемному полі."""
    errors = _problems(data)
    if errors:
        raise errors[0]


def collect_errors(data):
    """Повертає список усіх ValidationError (порожній, якщо дані коректні)."""
    return _problems(data)

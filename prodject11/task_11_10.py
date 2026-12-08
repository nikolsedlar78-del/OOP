"""Задача 11.10 (S+O+L+I+D): сервіс реєстрації користувача."""
import re
from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass(frozen=True)
class User:
    """Дані користувача."""

    name: str
    email: str
    password: str


class ValidationError(Exception):
    """Порушення правила (атрибути: field, message)."""

    def __init__(self, field, message):
        self.field = field
        self.message = message
        super().__init__(f"{field}: {message}")


class RegistrationError(Exception):
    """Реєстрація відхилена (атрибут: errors — список ValidationError)."""

    def __init__(self, errors):
        self.errors = list(errors)
        super().__init__("; ".join(str(e) for e in self.errors))


# --- Абстракції (ISP: читання й запис розділені) ---
class UserReader(ABC):
    """Лише читання."""

    @abstractmethod
    def email_exists(self, email):
        """True, якщо email уже зареєстровано."""


class UserWriter(ABC):
    """Лише запис."""

    @abstractmethod
    def save(self, user):
        """Зберігає користувача."""


class Notifier(ABC):
    """Сповіщувач."""

    @abstractmethod
    def send(self, to, text):
        """Надсилає повідомлення."""


class Validator(ABC):
    """Правило перевірки. Контракт (LSP): кидає лише ValidationError."""

    @abstractmethod
    def validate(self, user):
        """Нічого не повертає; кидає ValidationError при порушенні."""


# --- Правила ---
class NonEmptyName(Validator):
    def validate(self, user):
        if not user.name or not user.name.strip():
            raise ValidationError("name", "ім'я не може бути порожнім")


class EmailFormat(Validator):
    def validate(self, user):
        if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", user.email or ""):
            raise ValidationError("email", "некоректний email")


class MinPasswordLength(Validator):
    def __init__(self, minimum=8):
        self.minimum = minimum

    def validate(self, user):
        if len(user.password or "") < self.minimum:
            raise ValidationError("password", f"мінімум {self.minimum} символів")


class UniqueEmail(Validator):
    """Залежить лише від UserReader (а не від повного репозиторію)."""

    def __init__(self, reader: UserReader):
        self._reader = reader

    def validate(self, user):
        if self._reader.email_exists(user.email):
            raise ValidationError("email", "email уже зайнятий")


class RegistrationService:
    """Оркеструє перевірки, збереження й сповіщення.

    Нові правила додаються у список validators — сервіс не змінюється.
    """

    def __init__(self, validators, writer: UserWriter, notifier: Notifier):
        self._validators = list(validators)
        self._writer = writer
        self._notifier = notifier

    def register(self, user):
        """Реєструє користувача або кидає RegistrationError зі ВСІМА помилками."""
        errors = []
        for v in self._validators:
            try:
                v.validate(user)
            except ValidationError as e:
                errors.append(e)
        if errors:
            raise RegistrationError(errors)
        self._writer.save(user)
        self._notifier.send(user.email, f"Вітаємо, {user.name}!")
        return user


# --- Фейки для тестів ---
class InMemoryUserRepository(UserReader, UserWriter):
    """Фейковий репозиторій у пам'яті."""

    def __init__(self):
        self.users = []

    def email_exists(self, email):
        return any(u.email == email for u in self.users)

    def save(self, user):
        self.users.append(user)


class FakeNotifier(Notifier):
    """Фейковий сповіщувач."""

    def __init__(self):
        self.sent = []

    def send(self, to, text):
        self.sent.append((to, text))

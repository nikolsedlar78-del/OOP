"""Задача 6.2: Notifier -> EmailNotifier, SmsNotifier, PushNotifier; broadcast."""
from .validation import require_str


class Notifier:
    """Базовий сповіщувач. send() перевіряє дані, _deliver() задають нащадки."""

    def send(self, to, text):
        """Надсилає повідомлення й повертає його текстове представлення."""
        to = require_str(to, "to")
        if not isinstance(text, str) or not text:
            raise ValueError("text must be a non-empty string")
        return self._deliver(to, text)

    def _deliver(self, to, text):
        raise NotImplementedError("subclasses must implement _deliver()")


class EmailNotifier(Notifier):
    """Сповіщення електронною поштою."""

    def _deliver(self, to, text):
        return f"Email to {to}: {text}"


class SmsNotifier(Notifier):
    """SMS: текст обрізається до MAX_LEN символів."""

    MAX_LEN = 20

    def _deliver(self, to, text):
        return f"SMS to {to}: {text[:self.MAX_LEN]}"


class PushNotifier(Notifier):
    """Push-сповіщення."""

    def _deliver(self, to, text):
        return f"Push to {to}: {text}"


def broadcast(notifiers, to, text):
    """Надсилає повідомлення всіма сповіщувачами; повертає список результатів."""
    return [n.send(to, text) for n in notifiers]

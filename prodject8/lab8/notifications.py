"""Задача 8.7: впровадження залежностей: Transport, Notifier."""
import smtplib
from abc import ABC, abstractmethod
from email.message import EmailMessage

from .validation import require_str, require_int


class Transport(ABC):
    """Інтерфейс транспорту повідомлень."""

    @abstractmethod
    def send(self, to, message):
        """Надсилає повідомлення адресату."""


class SmtpTransport(Transport):
    """Надсилання через SMTP. Фабрика з'єднання передається ззовні (для тестів)."""

    def __init__(self, host, port=25, sender="noreply@example.com", smtp_factory=smtplib.SMTP):
        self.host = require_str(host, "host")
        self.port = require_int(port, "port", minimum=1, maximum=65535)
        self.sender = require_str(sender, "sender")
        self._factory = smtp_factory

    def send(self, to, message):
        msg = EmailMessage()
        msg["From"] = self.sender
        msg["To"] = require_str(to, "to")
        msg["Subject"] = "Notification"
        msg.set_content(require_str(message, "message"))
        with self._factory(self.host, self.port) as server:
            server.send_message(msg)


class FakeTransport(Transport):
    """Тестовий транспорт: запам'ятовує надіслані повідомлення."""

    def __init__(self):
        self._sent = []

    def send(self, to, message):
        self._sent.append((require_str(to, "to"), require_str(message, "message")))

    @property
    def sent(self):
        """Надіслані пари (to, message) — кортеж-копія."""
        return tuple(self._sent)


class Notifier:
    """Надсилає сповіщення через переданий транспорт.

    Зв'язок: АГРЕГАЦІЯ (залежність впроваджується ззовні й не належить Notifier;
    один транспорт можуть ділити кілька сповіщувачів).
    """

    def __init__(self, transport):
        if not isinstance(transport, Transport):
            raise TypeError("transport must be a Transport")
        self._transport = transport

    def notify(self, to, text):
        """Надсилає `Notification: <text>` адресату."""
        self._transport.send(to, f"Notification: {require_str(text, 'text')}")

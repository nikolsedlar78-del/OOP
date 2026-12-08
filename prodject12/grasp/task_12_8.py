"""Задача 12.8 — Indirection."""

from ._check import raises


class ChatRoom:
    """Кімната чату, що розсилає повідомлення між учасниками.

    GRASP: Indirection (посередник). Користувачі спілкуються лише через
    кімнату й нічого не знають один про одного, тож зв'язність між ними
    нульова. Склад учасників змінюється лише в кімнаті.
    """

    def __init__(self):
        self._members = []

    def add(self, user):
        """Додає учасника до кімнати."""
        self._members.append(user)

    def remove(self, user):
        """Прибирає учасника з кімнати."""
        self._members.remove(user)

    def broadcast(self, sender, message):
        """Надсилає message усім учасникам, крім відправника."""
        for member in list(self._members):
            if member is not sender:
                member.receive(message)


class ChatUser:
    """Користувач чату: знає лише свою кімнату, інших учасників не знає."""

    def __init__(self, name):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Ім'я має бути непорожнім рядком")
        self._name = name
        self._room = None
        self._inbox = []

    def join(self, room):
        """Входить до кімнати; повторний вхід — RuntimeError."""
        if self._room is not None:
            raise RuntimeError("Користувач уже в кімнаті")
        room.add(self)
        self._room = room

    def leave(self):
        """Виходить із кімнати; поза кімнатою — RuntimeError."""
        if self._room is None:
            raise RuntimeError("Користувач не в кімнаті")
        self._room.remove(self)
        self._room = None

    def say(self, text):
        """Надсилає text усім в кімнаті; поза кімнатою — RuntimeError."""
        if self._room is None:
            raise RuntimeError("Спочатку увійдіть до кімнати")
        self._room.broadcast(self, f"{self._name}: {text}")

    def receive(self, message):
        """Отримує повідомлення (викликається кімнатою)."""
        self._inbox.append(message)

    def inbox(self):
        """Повертає кортеж отриманих повідомлень."""
        return tuple(self._inbox)


def main():
    """Демонстрація та перевірки."""
    room = ChatRoom()
    anna, bob, carl = ChatUser("Анна"), ChatUser("Богдан"), ChatUser("Карл")
    for user in (anna, bob, carl):
        user.join(room)
    anna.say("Привіт")
    assert bob.inbox() == ("Анна: Привіт",) and carl.inbox() == ("Анна: Привіт",)
    assert anna.inbox() == ()  # відправник свого не отримує
    bob.leave()
    anna.say("Є хто?")
    assert bob.inbox() == ("Анна: Привіт",)  # після leave нічого не надходить
    assert carl.inbox() == ("Анна: Привіт", "Анна: Є хто?")
    assert raises(RuntimeError, bob.say, "Я тут?")  # поза кімнатою
    assert raises(RuntimeError, bob.leave)
    print("12.8: Карл отримав:", carl.inbox())


if __name__ == "__main__":
    main()

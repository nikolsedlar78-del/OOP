"""Задача 13.8 — патерн Command."""

from abc import ABC, abstractmethod


class TextEditor:
    """Одержувач команд: зберігає текст і вміє вставляти та видаляти."""

    def __init__(self, text=""):
        if not isinstance(text, str):
            raise TypeError("Текст має бути рядком")
        self._text = text

    def content(self):
        """Повертає поточний текст."""
        return self._text

    def insert(self, pos, text):
        """Вставляє text у позицію pos (0..довжина тексту)."""
        if not 0 <= pos <= len(self._text):
            raise ValueError("Позиція поза межами тексту")
        self._text = self._text[:pos] + text + self._text[pos:]

    def delete(self, pos, length):
        """Видаляє length символів з pos і повертає видалений фрагмент."""
        if pos < 0 or length < 0 or pos + length > len(self._text):
            raise ValueError("Діапазон поза межами тексту")
        removed = self._text[pos:pos + length]
        self._text = self._text[:pos] + self._text[pos + length:]
        return removed


class Command(ABC):
    """Абстракція команди: виконання та скасування над редактором."""

    @abstractmethod
    def execute(self, editor):
        """Виконує дію над editor."""

    @abstractmethod
    def undo(self, editor):
        """Скасовує дію над editor."""


def _check_pos(pos):
    if isinstance(pos, bool) or not isinstance(pos, int) or pos < 0:
        raise ValueError("Позиція має бути невід'ємним цілим числом")


class InsertCommand(Command):
    """Вставка тексту в позицію."""

    def __init__(self, pos, text):
        _check_pos(pos)
        if not isinstance(text, str) or not text:
            raise ValueError("Текст для вставки має бути непорожнім рядком")
        self._pos, self._text = pos, text

    def execute(self, editor):
        editor.insert(self._pos, self._text)

    def undo(self, editor):
        editor.delete(self._pos, len(self._text))


class DeleteCommand(Command):
    """Видалення length символів з позиції (видалене запам'ятовується для undo)."""

    def __init__(self, pos, length):
        _check_pos(pos)
        if isinstance(length, bool) or not isinstance(length, int) or length < 1:
            raise ValueError("Довжина має бути цілим числом не менше 1")
        self._pos, self._length = pos, length
        self._removed = ""

    def execute(self, editor):
        self._removed = editor.delete(self._pos, self._length)

    def undo(self, editor):
        editor.insert(self._pos, self._removed)


class History:
    """Інвокер (патерн Command): виконує команди та веде стеки undo/redo.

    Команда, що завершилася помилкою, в історію не потрапляє. Нова команда
    очищає стек redo. Нові типи команд додаються без змін у History.
    """

    def __init__(self, editor):
        self._editor = editor
        self._done = []
        self._undone = []

    def execute(self, command):
        """Виконує команду й запам'ятовує її."""
        command.execute(self._editor)  # якщо кине виняток, нічого не запишемо
        self._done.append(command)
        self._undone.clear()

    def undo(self):
        """Скасовує останню команду; False, якщо скасовувати нічого."""
        if not self._done:
            return False
        command = self._done.pop()
        command.undo(self._editor)
        self._undone.append(command)
        return True

    def redo(self):
        """Повторює скасовану команду; False, якщо повторювати нічого."""
        if not self._undone:
            return False
        command = self._undone.pop()
        command.execute(self._editor)
        self._done.append(command)
        return True


def main():
    """Демонстрація, зокрема нова команда без зміни History."""
    editor = TextEditor()
    history = History(editor)
    history.execute(InsertCommand(0, "Hello"))
    history.execute(InsertCommand(5, " world"))
    history.execute(DeleteCommand(0, 6))
    print("13.8:", repr(editor.content()))
    history.undo()
    print("      undo ->", repr(editor.content()))
    history.redo()
    print("      redo ->", repr(editor.content()))

    class ReplaceCommand(Command):  # нова команда — лише новий клас
        def __init__(self, pos, length, text):
            self._pos, self._length, self._text = pos, length, text
            self._removed = ""

        def execute(self, ed):
            self._removed = ed.delete(self._pos, self._length)
            ed.insert(self._pos, self._text)

        def undo(self, ed):
            ed.delete(self._pos, len(self._text))
            ed.insert(self._pos, self._removed)

    history.execute(ReplaceCommand(0, 5, "WORLD"))
    assert editor.content() == "WORLD"
    history.undo()
    assert editor.content() == "world"


if __name__ == "__main__":
    main()

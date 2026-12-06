"""Задача 6.5: TextFormatter і його нащадки; Pipeline."""
import re

from .validation import require_str


class TextFormatter:
    """Базовий форматувальник. format() перевіряє тип, _apply() задають нащадки."""

    def format(self, s):
        """Повертає відформатований рядок; TypeError для не-рядка."""
        if not isinstance(s, str):
            raise TypeError("text must be a string")
        return self._apply(s)

    def _apply(self, s):
        raise NotImplementedError("subclasses must implement _apply()")


class UpperFormatter(TextFormatter):
    """Верхній регістр."""

    def _apply(self, s):
        return s.upper()


class ReverseFormatter(TextFormatter):
    """Розвертає рядок."""

    def _apply(self, s):
        return s[::-1]


class TrimFormatter(TextFormatter):
    """Прибирає пробіли з країв."""

    def _apply(self, s):
        return s.strip()


class CensorFormatter(TextFormatter):
    """Замінює заборонені слова (цілі слова, без урахування регістру) на '*'."""

    def __init__(self, words):
        if isinstance(words, str):
            raise TypeError("words must be a collection of strings, not a string")
        self.words = [require_str(w, "word") for w in words]
        if self.words:
            alternatives = "|".join(re.escape(w) for w in sorted(self.words, key=len, reverse=True))
            self._pattern = re.compile(rf"\b(?:{alternatives})\b", re.IGNORECASE)
        else:
            self._pattern = None

    def _apply(self, s):
        if self._pattern is None:
            return s
        return self._pattern.sub(lambda m: "*" * len(m.group()), s)


class Pipeline:
    """Послідовно застосовує список форматувальників."""

    def __init__(self, formatters=()):
        self._formatters = []
        for f in formatters:
            self.add(f)

    def add(self, formatter):
        """Додає форматувальник у кінець ланцюжка (повертає self)."""
        if not isinstance(formatter, TextFormatter):
            raise TypeError("formatter must be a TextFormatter")
        self._formatters.append(formatter)
        return self

    def __len__(self):
        return len(self._formatters)

    def run(self, s):
        """Пропускає рядок через усі форматувальники."""
        for f in self._formatters:
            s = f.format(s)
        return s

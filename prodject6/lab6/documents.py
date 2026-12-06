"""Задача 6.9: Document -> PlainText, Markdown, Html (візитор над елементами)."""
import html

from .validation import require_str, require_int


class Element:
    """Елемент документа. accept() викликає потрібний метод рендерера."""

    def accept(self, renderer):
        raise NotImplementedError("subclasses must implement accept()")


class Heading(Element):
    """Заголовок рівня 1..6."""

    def __init__(self, text, level=1):
        self.text = require_str(text, "text")
        self.level = require_int(level, "level", minimum=1, maximum=6)

    def accept(self, renderer):
        return renderer.heading(self)


class Paragraph(Element):
    """Абзац тексту."""

    def __init__(self, text):
        self.text = require_str(text, "text")

    def accept(self, renderer):
        return renderer.paragraph(self)


class BulletList(Element):
    """Маркований список (мінімум один пункт)."""

    def __init__(self, items):
        if isinstance(items, str):
            raise TypeError("items must be a collection of strings, not a string")
        self.items = tuple(require_str(i, "item") for i in items)
        if not self.items:
            raise ValueError("list must have at least one item")

    def accept(self, renderer):
        return renderer.bullet_list(self)


class Document:
    """Базовий рендерер: render() обробляє елементи, формат задають нащадки."""

    separator = "\n\n"

    def render(self, elements):
        """Перетворює елементи на рядок у форматі рендерера."""
        parts = []
        for element in elements:
            if not isinstance(element, Element):
                raise TypeError("render() accepts only Element instances")
            parts.append(element.accept(self))
        return self.separator.join(parts)

    def heading(self, el):
        raise NotImplementedError

    def paragraph(self, el):
        raise NotImplementedError

    def bullet_list(self, el):
        raise NotImplementedError


class PlainText(Document):
    """Звичайний текст."""

    def heading(self, el):
        if el.level == 1:
            return f"{el.text.upper()}\n{'=' * len(el.text)}"
        if el.level == 2:
            return f"{el.text}\n{'-' * len(el.text)}"
        return el.text

    def paragraph(self, el):
        return el.text

    def bullet_list(self, el):
        return "\n".join(f"* {i}" for i in el.items)


class Markdown(Document):
    """Markdown."""

    def heading(self, el):
        return f"{'#' * el.level} {el.text}"

    def paragraph(self, el):
        return el.text

    def bullet_list(self, el):
        return "\n".join(f"- {i}" for i in el.items)


class Html(Document):
    """HTML (текст екранується)."""

    separator = "\n"

    def heading(self, el):
        return f"<h{el.level}>{html.escape(el.text)}</h{el.level}>"

    def paragraph(self, el):
        return f"<p>{html.escape(el.text)}</p>"

    def bullet_list(self, el):
        lis = "".join(f"<li>{html.escape(i)}</li>" for i in el.items)
        return f"<ul>{lis}</ul>"

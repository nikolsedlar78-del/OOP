"""Задача 9.6: менеджери ресурсів."""
from contextlib import contextmanager


class Resource:
    """Ресурс як клас-менеджер контексту; події пише в log."""

    def __init__(self, name, log):
        self.name = name
        self.log = log

    def __enter__(self):
        """Відкриває ресурс."""
        self.log.append(f"open {self.name}")
        return self

    def __exit__(self, exc_type, exc, tb):
        """Закриває ресурс (також при помилці); виняток не гаситься."""
        self.log.append(f"close {self.name}")
        return False


@contextmanager
def opened(name, log):
    """Те саме через @contextmanager; закриття гарантовано завдяки finally."""
    log.append(f"open {name}")
    try:
        yield name
    finally:
        log.append(f"close {name}")

"""Задача 8.9: рекурсивна композиція File / Folder."""
from .validation import require_int


def _check_name(name):
    if not isinstance(name, str) or not name.strip() or "/" in name:
        raise ValueError("name must be a non-empty string without '/'")
    return name


class Node:
    """Вузол файлової системи."""

    def __init__(self, name):
        self._name = _check_name(name)

    @property
    def name(self):
        return self._name

    def find(self, name):
        """Шлях до першого вузла з іменем name (напр. `root/dir/file`) або None."""
        _check_name(name)
        return self._find(name, "")

    def _find(self, name, prefix):
        raise NotImplementedError


class File(Node):
    """Файл (незмінний): ім'я та розмір у байтах."""

    def __init__(self, name, size):
        super().__init__(name)
        self._size = require_int(size, "size", minimum=0)

    @property
    def size(self):
        return self._size

    def total_size(self):
        return self._size

    def count_files(self):
        return 1

    def _find(self, name, prefix):
        return prefix + self._name if self._name == name else None


class Folder(Node):
    """Папка, що може містити файли й інші папки.

    Зв'язок: КОМПОЗИЦІЯ. Вкладені файли та папки створює сама папка
    (add_file / add_folder); чужі вузли додати не можна.
    """

    def __init__(self, name):
        super().__init__(name)
        self._children = {}

    def _register(self, node):
        if node.name in self._children:
            raise ValueError(f"'{node.name}' already exists in '{self._name}'")
        self._children[node.name] = node
        return node

    def add_file(self, name, size):
        """Створює файл у цій папці й повертає його."""
        return self._register(File(name, size))

    def add_folder(self, name):
        """Створює вкладену папку й повертає її."""
        return self._register(Folder(name))

    def folder(self, name):
        """Вкладена папка за іменем; KeyError, якщо немає (або це файл)."""
        child = self._children.get(name)
        if not isinstance(child, Folder):
            raise KeyError(name)
        return child

    def names(self):
        """Імена вмісту (кортеж)."""
        return tuple(self._children)

    def total_size(self):
        return sum(c.total_size() for c in self._children.values())

    def count_files(self):
        return sum(c.count_files() for c in self._children.values())

    def _find(self, name, prefix):
        path = prefix + self._name
        if self._name == name:
            return path
        for child in self._children.values():
            found = child._find(name, path + "/")
            if found is not None:
                return found
        return None

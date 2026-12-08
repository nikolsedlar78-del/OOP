"""Задача 10.7: бінарне дерево пошуку."""


class _Node:
    """Вузол дерева."""

    __slots__ = ("key", "left", "right")

    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BST:
    """Бінарне дерево пошуку (унікальні ключі)."""

    def __init__(self, items=()):
        self._root = None
        self._size = 0
        for x in items:
            self.insert(x)

    def insert(self, key):
        """Вставляє ключ; повертає True, якщо додано (дублікати ігноруються)."""
        if self._root is None:
            self._root = _Node(key)
            self._size = 1
            return True
        node = self._root
        while True:
            if key == node.key:
                return False
            side = "left" if key < node.key else "right"
            nxt = getattr(node, side)
            if nxt is None:
                setattr(node, side, _Node(key))
                self._size += 1
                return True
            node = nxt

    def __contains__(self, key):
        node = self._root
        while node:
            if key == node.key:
                return True
            node = node.left if key < node.key else node.right
        return False

    def __len__(self):
        return self._size

    def height(self):
        """Висота дерева (порожнє — 0, один вузол — 1)."""
        def h(node):
            return 0 if node is None else 1 + max(h(node.left), h(node.right))
        return h(self._root)

    def __iter__(self):
        """Обхід зліва направо (зростання) через генератор."""
        def walk(node):
            if node:
                yield from walk(node.left)
                yield node.key
                yield from walk(node.right)
        return walk(self._root)

    def min(self):
        """Мінімальний ключ; ValueError, якщо дерево порожнє."""
        if self._root is None:
            raise ValueError("дерево порожнє")
        node = self._root
        while node.left:
            node = node.left
        return node.key

    def max(self):
        """Максимальний ключ; ValueError, якщо дерево порожнє."""
        if self._root is None:
            raise ValueError("дерево порожнє")
        node = self._root
        while node.right:
            node = node.right
        return node.key

"""Задача 5.9: Stack -> LimitedStack, CountingStack."""
from .validation import require_int


class StackFullError(Exception):
    """Спроба push у переповнений стек."""


class Stack:
    """Простий стек (LIFO)."""

    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if not self._items:
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self):
        if not self._items:
            raise IndexError("peek from empty stack")
        return self._items[-1]

    def is_empty(self):
        return not self._items

    def __len__(self):
        return len(self._items)


class LimitedStack(Stack):
    """Стек з обмеженням розміру max_size; push кидає StackFullError."""

    def __init__(self, max_size):
        super().__init__()
        self.max_size = require_int(max_size, "max_size", minimum=1)

    def push(self, item):
        if len(self) >= self.max_size:
            raise StackFullError(f"stack is full (max {self.max_size})")
        super().push(item)


class CountingStack(Stack):
    """Стек, що рахує кожен виклик push."""

    def __init__(self):
        super().__init__()
        self.push_count = 0

    def push(self, item):
        self.push_count += 1
        super().push(item)

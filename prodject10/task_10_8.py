"""Задача 10.8: Enum, IntEnum і задачі."""
from dataclasses import dataclass
from enum import Enum, IntEnum


class Status(Enum):
    """Статус задачі."""

    TODO = "todo"
    DOING = "doing"
    DONE = "done"


class Priority(IntEnum):
    """Пріоритет (порівнюється як число)."""

    LOW = 1
    MEDIUM = 2
    HIGH = 3


_NEXT = {Status.TODO: Status.DOING, Status.DOING: Status.DONE}


@dataclass
class Task:
    """Задача з назвою, пріоритетом і статусом."""

    title: str
    priority: Priority
    status: Status = Status.TODO

    def advance(self):
        """Переводить статус todo → doing → done; для done — ValueError."""
        if self.status not in _NEXT:
            raise ValueError(f"задача {self.title!r} уже завершена")
        self.status = _NEXT[self.status]


def by_status(tasks, status):
    """Список задач із заданим статусом."""
    return [t for t in tasks if t.status == status]


def next_task(tasks):
    """Незавершена задача з найвищим пріоритетом (None, якщо таких немає).

    При однаковому пріоритеті — перша за порядком у списку.
    """
    pending = [t for t in tasks if t.status != Status.DONE]
    return max(pending, key=lambda t: t.priority, default=None)

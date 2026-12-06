"""Задача 6.7: Media -> Song, Podcast, Video; MediaQueue."""
from .validation import require_str, require_number, require_int


def format_duration(seconds):
    """Форматує секунди як m:ss або h:mm:ss."""
    seconds = int(seconds)
    h, rest = divmod(seconds, 3600)
    m, s = divmod(rest, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"


class Media:
    """Базовий медіа-об'єкт: назва і тривалість у секундах."""

    def __init__(self, title, seconds):
        self.title = require_str(title, "title")
        self._seconds = require_number(seconds, "seconds", minimum=0)

    def duration(self):
        """Тривалість у секундах."""
        return self._seconds

    def play(self):
        """Відтворення; повертає рядок-опис."""
        raise NotImplementedError("subclasses must implement play()")


class Song(Media):
    """Пісня."""

    def play(self):
        return f"Playing song: {self.title} ({format_duration(self._seconds)})"


class Podcast(Media):
    """Подкаст з номером епізоду."""

    def __init__(self, title, seconds, episode):
        super().__init__(title, seconds)
        self.episode = require_int(episode, "episode", minimum=1)

    def play(self):
        return f"Playing podcast: {self.title}, episode {self.episode} ({format_duration(self._seconds)})"


class Video(Media):
    """Відео з роздільною здатністю."""

    def __init__(self, title, seconds, resolution="1080p"):
        super().__init__(title, seconds)
        self.resolution = require_str(resolution, "resolution")

    def play(self):
        return f"Playing video: {self.title} [{self.resolution}] ({format_duration(self._seconds)})"


class MediaQueue:
    """Черга медіа: загальна тривалість і послідовне відтворення."""

    def __init__(self):
        self._items = []

    def add(self, media):
        """Додає медіа в кінець черги (повертає self)."""
        if not isinstance(media, Media):
            raise TypeError("only Media instances can be queued")
        self._items.append(media)
        return self

    def __len__(self):
        return len(self._items)

    def total_duration(self):
        """Сумарна тривалість у секундах."""
        return sum(m.duration() for m in self._items)

    def play_all(self):
        """Відтворює все по черзі; повертає список рядків."""
        return [m.play() for m in self._items]

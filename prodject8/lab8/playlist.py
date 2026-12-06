"""Задача 8.10: Playlist, Song, поверхневе й глибоке копіювання."""
import copy

from .validation import require_str, require_number


class Song:
    """Пісня (змінювана: назву можна змінити)."""

    def __init__(self, title, artist, seconds=0):
        self.title = title
        self.artist = require_str(artist, "artist")
        self.seconds = require_number(seconds, "seconds", minimum=0)

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        self._title = require_str(value, "title")

    def __repr__(self):
        return f"Song({self._title!r}, {self.artist!r})"


class Playlist:
    """Плейлист, що містить об'єкти Song.

    Зв'язок: АГРЕГАЦІЯ (пісні передаються ззовні й можуть бути спільними
    між плейлистами). shallow_copy() ділить пісні з оригіналом,
    deep_copy() створює незалежні копії пісень.
    """

    def __init__(self, name, songs=()):
        self.name = require_str(name, "name")
        self._songs = []
        for song in songs:
            self.add(song)

    def add(self, song):
        if not isinstance(song, Song):
            raise TypeError("only Song instances can be added")
        self._songs.append(song)

    def songs(self):
        """Пісні плейлиста (кортеж посилань на ті самі об'єкти)."""
        return tuple(self._songs)

    def total_duration(self):
        return sum(s.seconds for s in self._songs)

    def __len__(self):
        return len(self._songs)

    def shallow_copy(self):
        """Новий плейлист з НОВИМ списком, але тими самими об'єктами Song."""
        return Playlist(self.name, self._songs)

    def deep_copy(self):
        """Повністю незалежна копія: пісні теж копіюються."""
        return Playlist(self.name, (copy.deepcopy(s) for s in self._songs))

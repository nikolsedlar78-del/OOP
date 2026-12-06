import pytest
from lab8.playlist import Playlist, Song


@pytest.fixture
def pl():
    return Playlist("Rock", [Song("Intro", "Band", 60), Song("Hit", "Band", 200)])


def test_shallow_copy_shares_songs(pl):
    sh = pl.shallow_copy()
    sh.songs()[0].title = "Changed"
    assert pl.songs()[0].title == "Changed"      # оригінал змінився


def test_deep_copy_does_not_share_songs(pl):
    dp = pl.deep_copy()
    dp.songs()[0].title = "Changed"
    assert pl.songs()[0].title == "Intro"        # оригінал не змінився


def test_shallow_copy_has_same_song_objects(pl):
    sh = pl.shallow_copy()
    assert all(a is b for a, b in zip(sh.songs(), pl.songs()))


def test_deep_copy_has_new_but_equal_song_objects(pl):
    dp = pl.deep_copy()
    for a, b in zip(dp.songs(), pl.songs()):
        assert a is not b
        assert (a.title, a.artist, a.seconds) == (b.title, b.artist, b.seconds)


def test_shallow_copy_has_independent_list(pl):
    sh = pl.shallow_copy()
    sh.add(Song("Extra", "Band"))
    assert len(sh) == 3 and len(pl) == 2


def test_deep_copy_has_independent_list(pl):
    dp = pl.deep_copy()
    dp.add(Song("Extra", "Band"))
    assert len(pl) == 2


def test_copies_are_new_playlists(pl):
    assert pl.shallow_copy() is not pl and pl.deep_copy() is not pl


def test_copies_keep_name_and_duration(pl):
    for c in (pl.shallow_copy(), pl.deep_copy()):
        assert c.name == "Rock" and c.total_duration() == 260


def test_copy_of_empty_playlist_boundary():
    e = Playlist("Empty")
    assert len(e.shallow_copy()) == 0 and len(e.deep_copy()) == 0
    assert e.total_duration() == 0


def test_song_shared_between_two_playlists():
    s = Song("Shared", "A")
    p1, p2 = Playlist("1", [s]), Playlist("2", [s])
    s.title = "Renamed"
    assert p1.songs()[0].title == p2.songs()[0].title == "Renamed"


def test_songs_returns_tuple(pl):
    assert isinstance(pl.songs(), tuple)


def test_add_rejects_non_song(pl):
    with pytest.raises(TypeError):
        pl.add("Hit")
    with pytest.raises(TypeError):
        Playlist("X", ["not a song"])


def test_invalid_song_data():
    with pytest.raises(ValueError):
        Song("", "A")
    with pytest.raises(ValueError):
        Song("T", "")
    with pytest.raises(ValueError):
        Song("T", "A", -1)
    s = Song("T", "A")
    with pytest.raises(ValueError):
        s.title = ""
    assert s.title == "T"


def test_invalid_playlist_name():
    with pytest.raises(ValueError):
        Playlist("")

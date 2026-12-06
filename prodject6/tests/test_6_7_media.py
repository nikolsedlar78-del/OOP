import pytest
from lab6.media import Media, Song, Podcast, Video, MediaQueue, format_duration


def test_play_song():
    assert Song("Imagine", 183).play() == "Playing song: Imagine (3:03)"


def test_play_podcast():
    assert Podcast("Talk", 1800, 5).play() == "Playing podcast: Talk, episode 5 (30:00)"


def test_play_video_default_resolution():
    assert Video("Film", 5400).play() == "Playing video: Film [1080p] (1:30:00)"


def test_duration_method():
    assert Song("S", 100).duration() == 100


@pytest.mark.parametrize("sec,expected", [(0, "0:00"), (59, "0:59"), (60, "1:00"),
                                          (3600, "1:00:00"), (3661, "1:01:01")])
def test_format_duration(sec, expected):
    assert format_duration(sec) == expected


def test_queue_total_duration():
    q = MediaQueue().add(Song("S", 100)).add(Podcast("P", 200, 1)).add(Video("V", 300))
    assert q.total_duration() == 600 and len(q) == 3


def test_queue_empty():
    q = MediaQueue()
    assert q.total_duration() == 0 and q.play_all() == []


def test_queue_play_all_in_order():
    q = MediaQueue()
    q.add(Song("A", 60))
    q.add(Video("B", 120, "720p"))
    assert q.play_all() == ["Playing song: A (1:00)", "Playing video: B [720p] (2:00)"]


def test_zero_duration_boundary():
    assert Song("Silence", 0).play() == "Playing song: Silence (0:00)"


@pytest.mark.parametrize("cls,args", [(Song, ("S", 1)), (Podcast, ("P", 1, 1)), (Video, ("V", 1))])
def test_isinstance_media(cls, args):
    assert isinstance(cls(*args), Media)


def test_base_play_not_implemented():
    with pytest.raises(NotImplementedError):
        Media("M", 1).play()


def test_queue_rejects_non_media():
    with pytest.raises(TypeError):
        MediaQueue().add("song")


def test_invalid_data():
    with pytest.raises(ValueError):
        Song("S", -1)
    with pytest.raises(ValueError):
        Song("", 10)
    with pytest.raises(ValueError):
        Song("S", "10")
    with pytest.raises(ValueError):
        Podcast("P", 10, 0)
    with pytest.raises(ValueError):
        Video("V", 10, "")

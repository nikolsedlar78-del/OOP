import pytest

from task_10_5 import chunks, primes, take, windows


def test_chunks():
    assert list(chunks([1, 2, 3, 4, 5], 2)) == [[1, 2], [3, 4], [5]]
    assert list(chunks([], 3)) == []
    assert list(chunks("abc", 5)) == [["a", "b", "c"]]


def test_windows():
    assert list(windows([1, 2, 3, 4], 2)) == [(1, 2), (2, 3), (3, 4)]
    assert list(windows([1, 2], 3)) == []
    assert list(windows([1, 2, 3], 3)) == [(1, 2, 3)]


def test_take_and_primes():
    assert list(take(primes(), 10)) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    assert list(take([1, 2], 5)) == [1, 2]
    assert list(take([1, 2], 0)) == []


def test_invalid_arguments():
    with pytest.raises(ValueError):
        chunks([1], 0)
    with pytest.raises(ValueError):
        windows([1], 0)
    with pytest.raises(ValueError):
        take([1], -1)


def _spy(log):
    for i in range(1000):
        log.append(i)
        yield i


def test_laziness():
    log = []
    g = chunks(_spy(log), 3)
    assert log == []                # створення генератора нічого не читає
    assert next(g) == [0, 1, 2]
    assert log == [0, 1, 2]         # прочитано рівно один шматок
    log.clear()
    w = windows(_spy(log), 2)
    assert log == []
    next(w)
    assert log == [0, 1]
    log.clear()
    assert list(take(_spy(log), 3)) == [0, 1, 2]
    assert log == [0, 1, 2]         # джерело не читається далі за потребу

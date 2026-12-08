"""Задача 10.5: ліниві генератори."""
from collections import deque
from itertools import islice


def chunks(seq, n):
    """Ліниво ділить послідовність на шматки довжини n (останній може бути коротшим)."""
    if n < 1:
        raise ValueError("n має бути >= 1")

    def gen():
        it = iter(seq)
        while True:
            chunk = list(islice(it, n))
            if not chunk:
                return
            yield chunk
    return gen()


def windows(seq, k):
    """Ліниво віддає ковзні вікна довжини k (кортежі)."""
    if k < 1:
        raise ValueError("k має бути >= 1")

    def gen():
        it = iter(seq)
        win = deque(islice(it, k), maxlen=k)
        if len(win) < k:
            return
        yield tuple(win)
        for x in it:
            win.append(x)
            yield tuple(win)
    return gen()


def take(iterable, n):
    """Ліниво бере перші n елементів (менше, якщо джерело коротше)."""
    if n < 0:
        raise ValueError("n має бути >= 0")

    def gen():
        if n == 0:
            return
        for i, x in enumerate(iterable, 1):
            yield x
            if i >= n:
                return
    return gen()


def primes():
    """Нескінченний генератор простих чисел."""
    found = []
    candidate = 2
    while True:
        if all(candidate % p for p in found if p * p <= candidate):
            found.append(candidate)
            yield candidate
        candidate += 1

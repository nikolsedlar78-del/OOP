"""Допоміжна функція для перевірок через assert."""


def raises(exc_type, func, *args, **kwargs):
    """Повертає True, якщо виклик func(*args, **kwargs) кидає exc_type."""
    try:
        func(*args, **kwargs)
    except exc_type:
        return True
    return False

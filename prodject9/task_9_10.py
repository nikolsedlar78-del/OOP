"""Задача 9.10: шари застосунку та ланцюжки винятків."""


class AppError(Exception):
    """Спільний базовий виняток застосунку."""


class NotFoundError(AppError):
    """Запис не знайдено в репозиторії (атрибут: id)."""

    def __init__(self, id):
        self.id = id
        super().__init__(f"запис {id!r} не знайдено")


class UserNotFoundError(AppError):
    """Користувача не знайдено (атрибут: user_id)."""

    def __init__(self, user_id):
        self.user_id = user_id
        super().__init__(f"користувача {user_id!r} не знайдено")


class BatchError(AppError):
    """Пакетна обробка завершилась із помилками.

    Атрибути:
        errors: список пар (елемент, виняток).
    """

    def __init__(self, errors):
        self.errors = list(errors)
        super().__init__(f"помилок у пакеті: {len(self.errors)}")


class Repository:
    """Сховище записів у словнику."""

    def __init__(self, items=None):
        self._items = dict(items or {})

    def get(self, id):
        """Повертає запис або кидає NotFoundError."""
        try:
            return self._items[id]
        except KeyError as e:
            raise NotFoundError(id) from e


class UserService:
    """Сервісний шар: перетворює NotFoundError на UserNotFoundError."""

    def __init__(self, repo):
        self.repo = repo

    def get_user(self, user_id):
        """Повертає користувача; помилку репозиторію зберігає як __cause__."""
        try:
            return self.repo.get(user_id)
        except NotFoundError as e:
            raise UserNotFoundError(user_id) from e


def process_all(items, fn):
    """Обробляє всі елементи fn; наприкінці кидає BatchError, якщо були помилки.

    Повертає список результатів, якщо помилок не було.
    """
    results, errors = [], []
    for item in items:
        try:
            results.append(fn(item))
        except Exception as e:
            errors.append((item, e))
    if errors:
        raise BatchError(errors)
    return results

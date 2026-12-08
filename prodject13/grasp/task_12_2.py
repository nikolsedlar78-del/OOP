"""Задача 12.2 — Creator."""

from ._check import raises


class Enrollment:
    """Запис студента на курс.

    Створюється лише курсом (див. Course.enroll), ззовні його не роблять.
    """

    def __init__(self, student):
        self._student = student

    @property
    def student(self):
        """Студент, записаний цим записом (лише читання)."""
        return self._student


class Course:
    """Курс із назвою та обмеженою кількістю місць.

    GRASP: Creator. Курс агрегує записи (Enrollment), містить дані для їх
    ініціалізації й сам веде облік, тому саме він створює Enrollment у
    enroll(). Дублікат і переповнення — це правила курсу, тому їх
    перевіряє теж він.
    """

    def __init__(self, title, capacity):
        """Створює курс; capacity — ціле число більше нуля."""
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Назва має бути непорожнім рядком")
        if isinstance(capacity, bool) or not isinstance(capacity, int):
            raise TypeError("Місткість має бути цілим числом")
        if capacity <= 0:
            raise ValueError("Місткість має бути більшою за нуль")
        self._title = title
        self._capacity = capacity
        self._enrollments = []

    def enroll(self, student):
        """Записує студента на курс і повертає створений Enrollment.

        ValueError, якщо студент уже записаний або місць немає.
        """
        if student is None or student == "":
            raise ValueError("Студент не вказаний")
        if any(e.student == student for e in self._enrollments):
            raise ValueError(f"{student} уже записаний на курс")
        if len(self._enrollments) >= self._capacity:
            raise ValueError("На курсі немає вільних місць")
        enrollment = Enrollment(student)
        self._enrollments.append(enrollment)
        return enrollment

    def students(self):
        """Повертає кортеж записаних студентів (змінити його не можна)."""
        return tuple(e.student for e in self._enrollments)


def main():
    """Демонстрація та перевірки."""
    python, java = Course("Python", 2), Course("Java", 5)
    assert isinstance(python.enroll("Іван"), Enrollment)
    python.enroll("Олена")
    assert python.students() == ("Іван", "Олена")
    assert isinstance(python.students(), tuple)
    assert raises(ValueError, python.enroll, "Іван")  # дублікат
    assert raises(ValueError, python.enroll, "Петро")  # переповнення
    assert java.students() == ()  # курси незалежні
    print(f"12.2: Python -> {python.students()}, Java -> {java.students()}")


if __name__ == "__main__":
    main()

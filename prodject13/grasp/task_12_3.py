"""Задача 12.3 — Controller."""


class TodoList:
    """Модель списку справ; нічого не знає про інтерфейс користувача.

    Методи повертають дані та кидають ValueError, а не друкують текст.
    """

    def __init__(self):
        self._items = []  # список [текст, виконано]

    def add(self, text):
        """Додає справу й повертає її номер (з 1)."""
        if not isinstance(text, str) or not text.strip():
            raise ValueError("Текст справи не може бути порожнім")
        self._items.append([text.strip(), False])
        return len(self._items)

    def done(self, number):
        """Позначає справу з номером number (з 1) виконаною."""
        if not 1 <= number <= len(self._items):
            raise ValueError(f"Справи №{number} немає")
        self._items[number - 1][1] = True

    def items(self):
        """Повертає кортеж пар (текст, виконано)."""
        return tuple((text, is_done) for text, is_done in self._items)


class TodoController:
    """Приймає команди користувача й керує моделлю TodoList.

    GRASP: Controller. Це перший об'єкт після UI, що отримує системну
    подію (команду). Він розбирає рядок, викликає модель і формує текстову
    відповідь. Модель не залежить від UI, а UI не містить логіки.
    """

    def __init__(self, todo_list):
        """Створює контролер для заданої моделі."""
        self._todo = todo_list

    def handle(self, command):
        """Виконує команду ("add текст", "done N", "list"), повертає відповідь."""
        name, _, argument = command.strip().partition(" ")
        argument = argument.strip()
        try:
            if name == "add":
                number = self._todo.add(argument)
                return f"Додано #{number}: {argument}"
            if name == "done":
                number = int(argument)
                self._todo.done(number)
                return f"Виконано #{number}"
            if name == "list":
                return self._format_list()
        except ValueError as error:
            return f"Помилка: {error}"
        return f"Невідома команда: {command.strip()!r}"

    def _format_list(self):
        """Формує текстовий список справ."""
        items = self._todo.items()
        if not items:
            return "Список порожній"
        lines = [
            f"{i}. [{'x' if is_done else ' '}] {text}"
            for i, (text, is_done) in enumerate(items, start=1)
        ]
        return "\n".join(lines)


def run_ui(controller, lines, out=print):
    """Тонкий UI: передає кожен рядок контролеру й виводить відповідь."""
    for line in lines:
        out(controller.handle(line))


def main():
    """Демонстрація та перевірки."""
    controller = TodoController(TodoList())
    assert controller.handle("add Купити молоко") == "Додано #1: Купити молоко"
    assert controller.handle("list") == "1. [ ] Купити молоко"
    assert controller.handle("done 1") == "Виконано #1"
    assert controller.handle("list") == "1. [x] Купити молоко"
    assert controller.handle("done 5").startswith("Помилка")  # немає справи
    assert controller.handle("done abc").startswith("Помилка")  # не число
    assert controller.handle("jump").startswith("Невідома команда")
    assert TodoController(TodoList()).handle("list") == "Список порожній"

    answers = []
    run_ui(TodoController(TodoList()), ["add A", "add B", "done 2", "list"], out=answers.append)
    assert answers[-1] == "1. [ ] A\n2. [x] B"
    print("12.3:", *answers, sep="\n  ")


if __name__ == "__main__":
    main()

"""Задача 13.3 — патерн Builder (з Director)."""

from dataclasses import dataclass

SIZES = (25, 30, 35, 40)


@dataclass(frozen=True)
class Pizza:
    """Незмінна піца: розмір, соус і добавки (кортеж)."""

    size: int
    sauce: str
    toppings: tuple = ()


class PizzaBuilder:
    """Покроково збирає піцу (патерн Builder).

    size(), sauce(), topping() повертають self, тож виклики можна ланцюжити.
    build() перевіряє обов'язкові параметри (розмір, соус) і повертає
    незмінну Pizza: подальші зміни білдера вже готову піцу не зачіпають.
    """

    def __init__(self):
        self.reset()

    def reset(self):
        """Скидає всі параметри й повертає self."""
        self._size = None
        self._sauce = None
        self._toppings = []
        return self

    def size(self, value):
        """Задає розмір (25, 30, 35 або 40 см)."""
        if isinstance(value, bool) or value not in SIZES:
            raise ValueError(f"Розмір має бути одним із {SIZES}")
        self._size = value
        return self

    def sauce(self, value):
        """Задає соус."""
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Соус має бути непорожнім рядком")
        self._sauce = value.strip()
        return self

    def topping(self, value):
        """Додає добавку."""
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Добавка має бути непорожнім рядком")
        self._toppings.append(value.strip())
        return self

    def build(self):
        """Повертає Pizza; без розміру чи соусу — ValueError."""
        if self._size is None:
            raise ValueError("Не задано розмір")
        if self._sauce is None:
            raise ValueError("Не задано соус")
        return Pizza(self._size, self._sauce, tuple(self._toppings))


class PizzaDirector:
    """Готові рецепти (Director): знає порядок кроків, а не деталі збирання."""

    def __init__(self, builder):
        self._builder = builder

    def margherita(self):
        """Маргарита."""
        return self._builder.reset().size(30).sauce("томатний").topping("моцарела").build()

    def pepperoni(self):
        """Пепероні."""
        return (
            self._builder.reset().size(35).sauce("томатний")
            .topping("моцарела").topping("пепероні").build()
        )

    def white(self):
        """Біла піца без добавок, лише з вершковим соусом."""
        return self._builder.reset().size(25).sauce("вершковий").build()


def main():
    """Демонстрація, зокрема новий рецепт без зміни наявних класів."""
    director = PizzaDirector(PizzaBuilder())
    print("13.3:", director.margherita(), director.pepperoni(), sep="\n  ")

    class VeganDirector(PizzaDirector):  # новий рецепт у підкласі
        def vegan(self):
            return self._builder.reset().size(30).sauce("томатний").topping("гриби").build()

    assert VeganDirector(PizzaBuilder()).vegan().toppings == ("гриби",)


if __name__ == "__main__":
    main()

"""Задача 12.4 — Low Coupling."""


class City:
    """Місто з назвою."""

    def __init__(self, name):
        self._name = name

    def name(self):
        """Повертає назву міста."""
        return self._name


class Address:
    """Адреса, що належить місту."""

    def __init__(self, city, street=""):
        self._city = city
        self._street = street

    def city_name(self):
        """Делегат: повертає назву міста, не розкриваючи об'єкт City."""
        return self._city.name()


class Customer:
    """Клієнт з адресою.

    Ланцюг Customer -> Address -> City прихований за делегатами
    city_name(), тож зовнішній код має справу лише з Customer.
    """

    def __init__(self, name, address):
        self._name = name
        self._address = address

    def city_name(self):
        """Делегат: повертає назву міста клієнта."""
        return self._address.city_name()


class Shipping:
    """Розрахунок вартості доставки за містом отримувача.

    GRASP: Low Coupling. Shipping знає лише метод city_name() і нічого не
    знає про Address та City. Тому працює з будь-яким об'єктом, що має
    city_name(), а зміна внутрішньої структури клієнта його не зачіпає.
    """

    def __init__(self, home_city="Київ", local_cost=50, other_cost=120):
        """Задає місто складу та ціни доставки (по місту / в інше місто)."""
        self._home_city = home_city
        self._local_cost = local_cost
        self._other_cost = other_cost

    def cost(self, customer):
        """Повертає вартість доставки для об'єкта з методом city_name()."""
        if customer.city_name() == self._home_city:
            return self._local_cost
        return self._other_cost


class Warehouse:
    """Не клієнт, але має city_name(): доводить, що Shipping не прив'язаний."""

    def city_name(self):
        return "Львів"


def main():
    """Демонстрація та перевірки."""
    kyiv = Customer("Іван", Address(City("Київ"), "Хрещатик, 1"))
    lviv = Customer("Олена", Address(City("Львів")))
    shipping = Shipping()
    assert kyiv.city_name() == "Київ"  # делегування через ланцюг
    assert shipping.cost(kyiv) == 50
    assert shipping.cost(lviv) == 120
    assert shipping.cost(Warehouse()) == 120  # будь-який об'єкт із city_name()
    print(f"12.4: Київ = {shipping.cost(kyiv)}, Львів = {shipping.cost(lviv)}, "
          f"Warehouse = {shipping.cost(Warehouse())}")


if __name__ == "__main__":
    main()

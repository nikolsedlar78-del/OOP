"""Демонстрація роботи всіх десяти класів лабораторної 2."""

from oop_tasks import (Employee, Temperature, Date, MathUtils, Config,
                       Ticket, Money, Person, Pizza, Registry)


def header(title):
    print(f"\n=== {title} ===")


def demo_employee():
    header("2.1 Employee")
    a, b, c = Employee("Іван"), Employee("Олена", 25000), Employee("Петро", 18000)
    print(a, b, c, sep="\n")
    print("Створено працівників (Employee.count):", Employee.count)
    b.raise_salary(10)
    print("Після підвищення Олени на 10%:", b.salary, "| Іван:", a.salary)


def demo_temperature():
    header("2.2 Temperature")
    t1 = Temperature(25)
    t2 = Temperature.from_fahrenheit(212)
    t3 = Temperature.from_kelvin(0)
    for t in (t1, t2, t3):
        print(f"{t.celsius:.2f} °C = {t.to_fahrenheit():.2f} °F")
    print("is_valid(-300):", Temperature.is_valid(-300), "| is_valid(-50):", Temperature.is_valid(-50))


def demo_date():
    header("2.3 Date")
    d1, d2 = Date(2024, 2, 10), Date.from_string("2023-02-10")
    d3 = Date.from_string("2023-12-31")
    for d in (d1, d2, d3):
        print(d, "— днів у місяці:", d.days_in_month(), "| рік високосний:", Date.is_leap(d.year))


def demo_math_utils():
    header("2.4 MathUtils (без створення об'єктів)")
    print("gcd(48, 18) =", MathUtils.gcd(48, 18))
    print("прості до 20:", [n for n in range(21) if MathUtils.is_prime(n)])
    print("factorial(6) =", MathUtils.factorial(6))
    print("fibonacci(0..10) =", [MathUtils.fibonacci(n) for n in range(11)])


def demo_config():
    header("2.5 Config")
    a, b, c = Config(), Config(theme="dark"), Config(language="en", debug=True)
    print("a:", a.get("theme"), a.get("language"), a.get("debug"))
    print("b:", b.get("theme"), b.get("language"), b.get("debug"))
    print("c:", c.get("theme"), c.get("language"), c.get("debug"))
    a.set("theme", "blue")
    print("Після a.set('theme', 'blue'): a =", a.get("theme"), "| b =", b.get("theme"),
          "| c =", c.get("theme"))
    print("Ключа 'volume' немає ніде:", a.get("volume"))


def demo_ticket():
    header("2.6 Ticket")
    tickets = [Ticket("Помилка входу"), Ticket("Нова функція"), Ticket()]
    for t in tickets:
        print(t)
    print("Ticket.created() =", Ticket.created())


def demo_money():
    header("2.7 Money")
    m1, m2, m3 = Money(1250), Money.from_float(19.99), Money.from_string("0.5")
    for m in (m1, m2, m3):
        print(f"{m} | {m.kopecks} коп. | to_float() = {m.to_float()}")


def demo_person():
    header("2.8 Person")
    p1, p2 = Person("Марія", "Шевченко"), Person.from_full_name("Іван Коваль")
    for p in (p1, p2):
        print(p.full_name(), "->", p.initials())


def demo_pizza():
    header("2.9 Pizza")
    p1 = Pizza().add("сир").add("гриби")
    p2 = Pizza(40).add("шинка")
    p3 = Pizza(25)
    for p in (p1, p2, p3):
        print(p, "-> ціна:", p.price(), "грн")
    print("Кожна піца має власний список добавок:",
          len({id(p1.toppings), id(p2.toppings), id(p3.toppings)}) == 3)


def demo_registry():
    header("2.10 Registry")
    a, b, c = Registry("альфа"), Registry("бета"), Registry("гамма")
    print("all():", Registry.all())
    print("find('бета'):", Registry.find("бета"), "| find('дельта'):", Registry.find("дельта"))
    Registry.clear()
    print("Після clear():", Registry.all())


if __name__ == "__main__":
    for demo in (demo_employee, demo_temperature, demo_date, demo_math_utils, demo_config,
                 demo_ticket, demo_money, demo_person, demo_pizza, demo_registry):
        demo()

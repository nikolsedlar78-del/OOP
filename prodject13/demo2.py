"""Демонстрація частини 2 (атрибути класу, classmethod, staticmethod).

Запуск: python demo2.py
"""

from oop_tasks2 import (
    Config,
    Date,
    Employee,
    MathUtils,
    Money,
    Person,
    Pizza,
    Registry,
    Temperature,
    Ticket,
)


def title(text):
    print(f"\n=== {text} ===")


def demo_employee():
    title("2.1 Employee")
    e1, e2, e3 = Employee("Іван"), Employee("Олена", 15000), Employee("Петро", 12000)
    e2.raise_salary(10)
    print(f"{e1}, {e2}, {e3}")
    print(f"Employee.count = {Employee.count} (спільний лічильник)")
    print(f"e1.raise_salary(0) = {e1.raise_salary(0)}; e3 не змінився: {e3.salary}")


def demo_temperature():
    title("2.2 Temperature")
    boiling = Temperature.from_fahrenheit(212)
    zero = Temperature.from_kelvin(273.15)
    body = Temperature(36.6)
    for t in (boiling, zero, body):
        print(f"{t} = {t.to_fahrenheit():.1f} °F")
    print(f"is_valid(-300) = {Temperature.is_valid(-300)}, is_valid(-273.15) = {Temperature.is_valid(-273.15)}")


def demo_date():
    title("2.3 Date")
    d1 = Date.from_string("2024-02-29")
    d2 = Date.from_string("2023-02-10")
    d3 = Date(2023, 4, 1)
    for d in (d1, d2, d3):
        print(f"{d}: днів у місяці = {d.days_in_month()}, рік високосний? {Date.is_leap(d.year)}")


def demo_math_utils():
    title("2.4 MathUtils (без створення об'єктів)")
    print(f"gcd(12, 18) = {MathUtils.gcd(12, 18)}")
    print(f"прості до 20: {[n for n in range(21) if MathUtils.is_prime(n)]}")
    print(f"factorial(5) = {MathUtils.factorial(5)}")
    print(f"fibonacci(0..10) = {[MathUtils.fibonacci(n) for n in range(11)]}")


def demo_config():
    title("2.5 Config")
    a, b, c = Config(), Config({"theme": "dark"}), Config()
    a.set("language", "en")
    print(f"a: theme={a.get('theme')}, language={a.get('language')}")
    print(f"b: theme={b.get('theme')}, language={b.get('language')}")
    print(f"c: theme={c.get('theme')}, language={c.get('language')}  (c не змінився)")
    print(f"Config.defaults = {Config.defaults}")


def demo_ticket():
    title("2.6 Ticket")
    t1, t2, t3 = Ticket(), Ticket(), Ticket()
    print(f"id: {t1.id}, {t2.id}, {t3.id}; створено: {Ticket.created()}")


def demo_money():
    title("2.7 Money")
    a = Money.from_float(12.5)
    b = Money.from_string("7,05")
    c = Money(5)
    print(f"{a} ({a.kopecks} коп.), {b}, {c}, to_float = {b.to_float()}")


def demo_person():
    title("2.8 Person")
    p1 = Person("Іван", "Коваль")
    p2 = Person.from_full_name("Олена Шевченко")
    for p in (p1, p2):
        print(f"{p.full_name()} -> {p.initials()}")


def demo_pizza():
    title("2.9 Pizza")
    p1 = Pizza().add("сир").add("гриби")
    p2 = Pizza(40).add("шинка")
    p3 = Pizza()
    print(f"p1 {p1.toppings}: {p1.price()} грн")
    print(f"p2 {p2.toppings}: {p2.price()} грн")
    print(f"p3 {p3.toppings}: {p3.price()} грн  (списки добавок не спільні)")


def demo_registry():
    title("2.10 Registry")
    Registry.clear()
    Registry("перший")
    second = Registry("другий")
    print(f"all: {Registry.all()}")
    print(f"find('другий') is second -> {Registry.find('другий') is second}")
    print(f"find('нема') -> {Registry.find('нема')}")
    Registry.clear()
    print(f"після clear: {Registry.all()}")


def main():
    for demo in (
        demo_employee,
        demo_temperature,
        demo_date,
        demo_math_utils,
        demo_config,
        demo_ticket,
        demo_money,
        demo_person,
        demo_pizza,
        demo_registry,
    ):
        demo()


if __name__ == "__main__":
    main()

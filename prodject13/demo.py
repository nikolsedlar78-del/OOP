"""Демонстрація роботи всіх класів.

Для кожного класу створюються 2–3 об'єкти, і видно, що їхні дані незалежні.
Запуск: python demo.py
"""

from oop_tasks import (
    Book,
    Car,
    Counter,
    Library,
    LightSwitch,
    Point,
    Product,
    Rectangle,
    Stack,
    Student,
)


def title(text):
    print(f"\n=== {text} ===")


def demo_point():
    title("1.1 Point")
    a, b, c = Point(0, 0), Point(3, 4), Point(3, 4)
    print(f"Відстань {a} -> {b}: {a.distance_to(b)}")
    b.move(1, 1)
    print(f"Після b.move(1, 1): b = {b}, c = {c}  (c не змінилась)")
    print(f"a — початок координат? {a.is_origin()}; c? {c.is_origin()}")


def demo_rectangle():
    title("1.2 Rectangle")
    r1, r2, r3 = Rectangle(3, 4), Rectangle(5, 5), Rectangle(2.5, 2)
    for r in (r1, r2, r3):
        print(
            f"{r}: площа = {r.area()}, периметр = {r.perimeter()}, "
            f"квадрат? {r.is_square()}"
        )


def demo_counter():
    title("1.3 Counter")
    a, b = Counter(), Counter()
    a.increment()
    a.increment()
    a.increment()
    b.decrement()  # не піде нижче 0
    print(f"a = {a.value()}, b = {b.value()}")
    a.reset()
    print(f"Після a.reset(): a = {a.value()}, b = {b.value()}")


def demo_book():
    title("1.4 Book")
    b1 = Book("Кобзар", "Т. Шевченко", 200)
    b2 = Book("Intermezzo", "М. Коцюбинський", 80)
    print(f"b1.read(50) -> прочитано {b1.read(50)}, прогрес {b1.progress():.0f}%")
    print(f"b2.read(100) -> прочитано {b2.read(100)} (більше немає), прогрес {b2.progress():.0f}%")
    print(f"b1 закінчена? {b1.is_finished()}; b2 закінчена? {b2.is_finished()}")


def demo_student():
    title("1.5 Student")
    s1 = Student("Шевченко", [90, 85, 100])
    s2 = Student("Іваненко", [55, 70])
    s3 = Student("Петренко")
    s2.add_grade(95)
    for s in (s1, s2, s3):
        avg = s.average()
        avg_text = "—" if avg is None else f"{avg:.1f}"
        print(
            f"{s.surname}: оцінки {s.grades}, середня = {avg_text}, "
            f"краща = {s.best()}, борг? {s.has_debt()}"
        )


def demo_light_switch():
    title("1.6 LightSwitch")
    kitchen, hall = LightSwitch(), LightSwitch()
    kitchen.toggle()
    kitchen.toggle()
    kitchen.toggle()
    hall.toggle()
    print(f"Кухня: світло {'є' if kitchen.is_on() else 'немає'}, перемикань {kitchen.switches()}")
    print(f"Коридор: світло {'є' if hall.is_on() else 'немає'}, перемикань {hall.switches()}")


def demo_stack():
    title("1.7 Stack")
    s1, s2 = Stack(), Stack()
    for x in (1, 2, 3):
        s1.push(x)
    s2.push(100)
    print(f"s1 = {s1}, s2 = {s2}")
    print(f"s1.peek() = {s1.peek()}, s1.pop() = {s1.pop()}, розмір s1 = {s1.size()}")
    print(f"s2 не змінився: {s2}")
    empty = Stack()
    print(f"pop() порожнього стека -> {empty.pop()}, is_empty = {empty.is_empty()}")


def demo_product():
    title("1.8 Product")
    milk = Product("Молоко", 40)
    cheese = Product("Сир", 200, 10)
    milk.set_discount(25)
    print(f"{milk}: ціна зі знижкою {milk.final_price()}, 3 шт = {milk.total(3)}")
    print(f"{cheese}: ціна зі знижкою {cheese.final_price()}, 2 шт = {cheese.total(2)}")


def demo_car():
    title("1.9 Car")
    a = Car("Toyota", tank_capacity=50, consumption=8, fuel=10)
    b = Car("Skoda", tank_capacity=45, consumption=6)
    print(f"{a}: запас ходу {a.range_left():.0f} км")
    print(f"Toyota проїхала {a.drive(200):.0f} км із 200 запланованих (пального не вистачило)")
    print(f"Skoda заправлено {b.refuel(60)} л (бак на 45 л), запас ходу {b.range_left():.0f} км")


def demo_library():
    title("1.10 Library")
    lib1, lib2 = Library(), Library()
    lib1.add(Book("Кобзар", "Шевченко", 200))
    lib1.add(Book("Гайдамаки", "Шевченко", 120))
    lib1.add(Book("Intermezzo", "Коцюбинський", 80))
    lib2.add(Book("Лісова пісня", "Леся Українка", 150))
    print(f"lib1: {lib1}, сторінок разом: {lib1.total_pages()}")
    print(f"Книги Шевченка: {[b.title for b in lib1.find('Шевченко')]}")
    print(f"Найдовша у lib1: {lib1.longest().title}")
    print(f"lib2: {lib2}, найдовша: {lib2.longest().title}  (lib2 не залежить від lib1)")


def main():
    for demo in (
        demo_point,
        demo_rectangle,
        demo_counter,
        demo_book,
        demo_student,
        demo_light_switch,
        demo_stack,
        demo_product,
        demo_car,
        demo_library,
    ):
        demo()


if __name__ == "__main__":
    main()

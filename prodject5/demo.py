"""Демонстрація лабораторної 5: запуск `python demo.py`."""
from lab5.animals import Dog, Cat, Cow
from lab5.vehicles import Car, Bike, Truck
from lab5.employees import Manager, Developer, Employee, total_payroll
from lab5.shapes import Rectangle, Square
from lab5.accounts import SavingsAccount, CheckingAccount, InsufficientFundsError
from lab5.people import Student, Teacher, Person, students_only
from lab5.movers import Duck, mro_names
from lab5.mixins import Point, Book
from lab5.stacks import LimitedStack, CountingStack, StackFullError
from lab5.game import Weapon, Potion, Armor, Inventory


def section(title):
    print(f"\n=== {title} ===")


section("5.1 Animal")
for a in (Dog("Rex", "husky"), Cat("Tom"), Cow("Burenka", 20)):
    print(a.intro())

section("5.2 Vehicle")
for v in (Car("Audi", 200), Bike("BMX", 30), Truck("MAN", 90, 20)):
    print(v.describe())

section("5.3 Employee")
staff = [Employee("Ann", 1000), Manager("Bob", 1500, 400), Developer("Eve", 2000, 3)]
print([e.pay() for e in staff], "total =", total_payroll(staff))

section("5.4 Shape")
print("Rectangle 3x4:", Rectangle(3, 4).area(), "| Square 5:", Square(5).area())

section("5.5 Account")
sa = SavingsAccount(1000, 0.1)
print("interest:", sa.add_interest(), "balance:", sa.balance)
ca = CheckingAccount(100, 50)
ca.withdraw(130)
print("checking balance after 130:", ca.balance)
try:
    ca.withdraw(100)
except InsufficientFundsError as e:
    print("error:", e)

section("5.6 Person")
people = [Student("Shevchenko", 19, "KN-21"), Teacher("Franko", 50, "Math"), Person("Koval", 33)]
for p in people:
    print(p.info())
print("students:", [s.surname for s in students_only(people)])

section("5.7 Multiple inheritance")
print("MRO:", " -> ".join(mro_names(Duck)))
print("Duck.move():", Duck().move())

section("5.8 Mixins")
p1, p2 = Point(1, 2), Point(1, 2)
print(repr(p1), p1 == p2)
print(repr(Book("Kobzar", "Shevchenko", 1840)))

section("5.9 Stack")
ls = LimitedStack(2)
ls.push(1)
ls.push(2)
try:
    ls.push(3)
except StackFullError as e:
    print("error:", e)
cs = CountingStack()
for i in range(4):
    cs.push(i)
print("push calls:", cs.push_count)

section("5.10 Inventory")
inv = Inventory()
for it in (Weapon("Dagger", 1, 5), Weapon("Sword", 3.5, 12), Potion("Elixir", 0.5, 30), Armor("Shield", 6, 8)):
    inv.add(it)
print("weight:", inv.total_weight(), "| weapons:", inv.of_type(Weapon), "| strongest:", inv.strongest_weapon())

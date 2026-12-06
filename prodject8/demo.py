"""Демонстрація лабораторної 8: запуск `python demo.py`."""
import gc
import weakref

from lab8.car import Car
from lab8.computer import Computer
from lab8.library import Book, Library, Reader
from lab8.teams import Employee, Team
from lab8.orders import Order, Product
from lab8.stack import Stack
from lab8.notifications import FakeTransport, Notifier
from lab8.entities import Orc, Tower, Rock, Health, attack, ComponentMissingError
from lab8.filesystem import Folder
from lab8.playlist import Playlist, Song


def section(title):
    print(f"\n=== {title} ===")


section("8.1 Car + Engine (композиція)")
car = Car("Audi", 150)
try:
    car.drive(10)
except RuntimeError as e:
    print("RuntimeError:", e)
car.start()
car.drive(42.5)
print("mileage:", car.mileage)

section("8.2 Computer")
pc = Computer({"name": "Ryzen 5", "value": 3.6, "price": 200},
              {"name": "Kingston", "value": 16, "price": 50},
              {"name": "Samsung SSD", "value": 512, "price": 70.5})
print(pc.spec())

section("8.3 Library / Reader (агрегація)")
books = [Book("Kobzar", "Shevchenko"), Book("Zakhar Berkut", "Franko")]
lib = Library("City library", books)
reader = Reader("Ann")
reader.borrow(lib, "Kobzar")
print("in library:", [b.title for b in lib.books()], "| reader:", [b.title for b in reader.books()])
reader.give_back(lib, "Kobzar")
ref = weakref.ref(lib)
del lib
gc.collect()
print("library alive:", ref() is not None, "| books alive:", [b.title for b in books])

section("8.4 Employee / Team (багато до багатьох)")
ann, bob = Employee("Ann", 1000), Employee("Bob", 1500)
dev, qa = Team("Dev"), Team("QA")
dev.add_member(ann); dev.add_member(bob); qa.add_member(ann)
print("Ann's teams:", [t.name for t in ann.teams()], "| Dev total:", dev.total_salary())
dev.remove_member(ann)
print("after removal:", [t.name for t in ann.teams()], "| Dev total:", dev.total_salary())

section("8.5 Order")
o = Order()
apple = Product("apple", 2.5)
o.add(apple, 2); o.add(apple, 3); o.add(Product("pear", 4.0))
print(o.lines(), "total:", o.total())

section("8.6 Stack (делегування)")
s = Stack()
s.push(1); s.push(2)
print("pop:", s.pop(), "| size:", s.size(), "| has append:", hasattr(s, "append"))

section("8.7 Notifier + FakeTransport")
fake = FakeTransport()
Notifier(fake).notify("ann@example.com", "Order shipped")
print(fake.sent)

section("8.8 Components")
orc, tower, rock = Orc(), Tower(), Rock()
print("orc hits rock:", attack(orc, rock), "| rock hp:", rock.get(Health).hp)
try:
    attack(rock, orc)
except ComponentMissingError as e:
    print("error:", e)

section("8.9 Folder tree")
root = Folder("root")
root.add_file("a.txt", 10)
docs = root.add_folder("docs")
docs.add_file("b.txt", 20)
docs.add_folder("sub").add_file("c.txt", 30)
print("size:", root.total_size(), "| files:", root.count_files(), "| find:", root.find("c.txt"), root.find("zzz"))

section("8.10 shallow vs deep copy")
pl = Playlist("Rock", [Song("Intro", "Band"), Song("Hit", "Band")])
shallow, deep = pl.shallow_copy(), pl.deep_copy()
shallow.songs()[0].title = "Changed via shallow"
print("original after shallow change:", pl.songs()[0].title)
deep.songs()[1].title = "Changed via deep"
print("original after deep change:   ", pl.songs()[1].title)

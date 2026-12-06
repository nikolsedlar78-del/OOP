"""Демонстрація лабораторної 6: запуск `python demo.py`."""
import itertools

from lab6.shapes import Circle, Rectangle, Triangle, total_area, largest, sort_by_area
from lab6.notifiers import EmailNotifier, SmsNotifier, PushNotifier, broadcast
from lab6.duck import Duck, Robot, Person, chorus
from lab6.payments import Card, PayPal, Crypto, cheapest
from lab6.formatters import (UpperFormatter, ReverseFormatter, TrimFormatter,
                             CensorFormatter, Pipeline)
from lab6.dispatch import describe, Calculator
from lab6.media import Song, Podcast, Video, MediaQueue
from lab6.generics import largest as largest_item, Score, TypedList
from lab6.documents import PlainText, Markdown, Html, Heading, Paragraph, BulletList
from lab6.game import Warrior, Mage, Archer, battle


def section(title):
    print(f"\n=== {title} ===")


section("6.1 Shape")
shapes = [Circle(1), Rectangle(2, 4), Triangle(3, 4, 5)]
print("total area:", round(total_area(shapes), 2))
print("largest:", type(largest(shapes)).__name__)
print("sorted:", [type(s).__name__ for s in sort_by_area(shapes)])

section("6.2 Notifier")
for line in broadcast([EmailNotifier(), SmsNotifier(), PushNotifier()], "bob", "Your order has been shipped today"):
    print(line)

section("6.3 Duck typing")
print(chorus([Duck(), Robot("R2-D2"), Person("Ann"), 42, None]))

section("6.4 Payments")
for m in (Card(), PayPal(), Crypto()):
    print(type(m).__name__, m.pay(1000))
print("cheapest:", type(cheapest([Card(), PayPal(), Crypto()], 1000)).__name__)

section("6.5 Pipeline")
pipe = Pipeline([TrimFormatter(), CensorFormatter(["bad"]), UpperFormatter(), ReverseFormatter()])
print(pipe.run("  this is bad text  "))

section("6.6 singledispatch")
for x in (7, 3.14159, "hello", [1, 2], {"a": 1}, None, True):
    print(describe(x))
print(Calculator().add(1, 2, 3), Calculator().add("a", "b", "c"))

section("6.7 Media")
q = MediaQueue().add(Song("Imagine", 183)).add(Podcast("Talk", 1800, 5)).add(Video("Film", 5400))
print("\n".join(q.play_all()))
print("total seconds:", q.total_duration())

section("6.8 Generics")
print(largest_item([3, 9, 2]), largest_item(["pear", "zebra"]), largest_item([Score(5), Score(20)]))
t = TypedList(int, [1, 2])
t.append(3)
try:
    t.append("four")
except TypeError as e:
    print("TypeError:", e)

section("6.9 Document")
elements = [Heading("Report", 1), Paragraph("All systems work."), BulletList(["fast", "simple"])]
for doc in (PlainText(), Markdown(), Html()):
    print(f"--- {type(doc).__name__} ---")
    print(doc.render(elements))

section("6.10 Battle")
rolls = itertools.cycle([0.1, 0.9])
team = [Warrior("Conan", 10), Mage("Merlin", mana=20), Archer("Robin", roll=lambda: next(rolls))]
print("rounds to defeat 100 hp:", battle(team, 100))

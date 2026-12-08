"""Тести розділу 13 (патерни проєктування), по 5+ тестів на задачу."""

import dataclasses
import importlib
import math

import pytest

from patterns.task_13_1 import AppConfig
from patterns.task_13_2 import Circle, Shape, ShapeFactory, Square, total_area
from patterns.task_13_3 import Pizza, PizzaBuilder, PizzaDirector
from patterns.task_13_4 import (
    LegacySensor,
    LegacySensorAdapter,
    Logger,
    OldLogger,
    OldLoggerAdapter,
    TemperatureSensor,
    report,
)
from patterns.task_13_5 import AddOn, Beverage, Caramel, Espresso, Milk, Sugar, Tea
from patterns.task_13_6 import (
    BubbleSort,
    ComparisonCounter,
    InsertionSort,
    MergeSort,
    SortStrategy,
    Sorter,
)
from patterns.task_13_7 import AlertObserver, Observer, PriceLogger, Stock
from patterns.task_13_8 import (
    DeleteCommand,
    History,
    InsertCommand,
    TextEditor,
)
from patterns.task_13_9 import (
    InvalidTransition,
    NewState,
    Order,
    OrderState,
)
from patterns.task_13_10 import (
    AddToCart,
    Book,
    Cart,
    CartListener,
    CartLogger,
    Electronics,
    FixedDiscount,
    GiftWrap,
    NoDiscount,
    PercentDiscount,
    ProductFactory,
    RemoveFromCart,
)
from patterns.task_13_10 import History as ShopHistory


# ---------------------------------------------------------------- 13.1 Singleton
@pytest.fixture(autouse=True)
def clean_config():
    AppConfig.reset()
    yield
    AppConfig.reset()


def test_13_1_same_object():
    assert AppConfig() is AppConfig()


def test_13_1_shared_data():
    AppConfig().set("theme", "dark")
    assert AppConfig().get("theme") == "dark"


def test_13_1_second_constructor_call_does_not_wipe_data():
    AppConfig().set("a", 1)
    AppConfig()
    assert AppConfig().get("a") == 1


def test_13_1_get_default():
    assert AppConfig().get("missing") is None
    assert AppConfig().get("missing", 42) == 42


def test_13_1_reset_clears_but_keeps_singleton():
    config = AppConfig()
    config.set("a", 1)
    AppConfig.reset()
    assert config.get("a") is None
    assert AppConfig() is config


@pytest.mark.parametrize("bad", ["", "  ", None, 5])
def test_13_1_invalid_key(bad):
    with pytest.raises(ValueError):
        AppConfig().set(bad, 1)


# ------------------------------------------------------------------ 13.2 Factory
def test_13_2_builtin_kinds():
    factory = ShapeFactory()
    assert factory.kinds() == ("circle", "rect", "square")
    assert factory.create("rect", 2, 3).area() == 6
    assert factory.create("square", 2).perimeter() == 8
    assert factory.create("circle", 1).area() == pytest.approx(math.pi)


def test_13_2_kind_is_case_insensitive():
    assert isinstance(ShapeFactory().create("  CIRCLE ", 1), Circle)


def test_13_2_unknown_kind():
    with pytest.raises(ValueError):
        ShapeFactory().create("hexagon", 1)


def test_13_2_register_new_kind_without_changing_factory():
    class Triangle(Shape):
        def __init__(self, b, h):
            self.b, self.h = b, h

        def area(self):
            return self.b * self.h / 2

        def perimeter(self):
            return 0

    factory = ShapeFactory()
    factory.register("triangle", Triangle)
    assert factory.create("triangle", 4, 3).area() == 6


def test_13_2_duplicate_register():
    with pytest.raises(ValueError):
        ShapeFactory().register("circle", Circle)


def test_13_2_registries_are_independent():
    a, b = ShapeFactory(), ShapeFactory()
    a.register("sq2", Square)
    assert "sq2" not in b.kinds()


def test_13_2_invalid_arguments():
    factory = ShapeFactory()
    with pytest.raises(ValueError):
        factory.create("circle", -1)
    with pytest.raises(ValueError):
        factory.create("circle", 0)
    with pytest.raises(TypeError):
        factory.create("circle", "1")
    with pytest.raises(TypeError):
        factory.register("bad", 123)
    factory.register("liar", lambda: "не фігура")
    with pytest.raises(TypeError):
        factory.create("liar")


def test_13_2_client_depends_on_abstraction():
    shapes = [ShapeFactory().create("square", 2), ShapeFactory().create("rect", 1, 5)]
    assert total_area(shapes) == 9
    assert total_area([]) == 0


# ------------------------------------------------------------------ 13.3 Builder
def test_13_3_build_complete_pizza():
    pizza = PizzaBuilder().size(30).sauce("томатний").topping("сир").topping("гриби").build()
    assert pizza == Pizza(30, "томатний", ("сир", "гриби"))


def test_13_3_no_toppings_is_allowed():
    assert PizzaBuilder().size(25).sauce("вершковий").build().toppings == ()


def test_13_3_missing_required_parameters():
    with pytest.raises(ValueError, match="розмір"):
        PizzaBuilder().sauce("томатний").build()
    with pytest.raises(ValueError, match="соус"):
        PizzaBuilder().size(30).build()
    with pytest.raises(ValueError):
        PizzaBuilder().build()


@pytest.mark.parametrize("bad", [0, 28, -30, "30", None, True])
def test_13_3_invalid_size(bad):
    with pytest.raises(ValueError):
        PizzaBuilder().size(bad)


def test_13_3_pizza_is_immutable():
    pizza = PizzaBuilder().size(30).sauce("томатний").build()
    with pytest.raises(dataclasses.FrozenInstanceError):
        pizza.size = 40


def test_13_3_later_builder_changes_do_not_affect_built_pizza():
    builder = PizzaBuilder().size(30).sauce("томатний").topping("сир")
    pizza = builder.build()
    builder.topping("гриби")
    assert pizza.toppings == ("сир",)


def test_13_3_director_recipes():
    director = PizzaDirector(PizzaBuilder())
    assert director.margherita().toppings == ("моцарела",)
    assert director.pepperoni().size == 35
    assert director.white().toppings == ()
    # білдер перевикористовується: рецепти не накопичують добавки
    assert director.margherita().toppings == ("моцарела",)


# ----------------------------------------------------------------- 13.4 Adapter
def test_13_4_sensor_adapter_conversion():
    assert LegacySensorAdapter(LegacySensor(212)).celsius() == pytest.approx(100)
    assert LegacySensorAdapter(LegacySensor(32)).celsius() == pytest.approx(0)
    assert LegacySensorAdapter(LegacySensor(-40)).celsius() == pytest.approx(-40)


def test_13_4_adapters_implement_target_interfaces():
    assert isinstance(LegacySensorAdapter(LegacySensor(0)), TemperatureSensor)
    assert isinstance(OldLoggerAdapter(OldLogger()), Logger)


def test_13_4_logger_adapter_maps_log_to_write_line():
    old = OldLogger()
    OldLoggerAdapter(old).log("привіт")
    OldLoggerAdapter(old, level="ERROR").log("біда")
    assert old.lines == [("INFO", "привіт"), ("ERROR", "біда")]


def test_13_4_client_works_through_abstractions_only():
    old = OldLogger()
    value = report(LegacySensorAdapter(LegacySensor(212)), OldLoggerAdapter(old))
    assert value == pytest.approx(100)
    assert old.lines == [("INFO", "Температура: 100.0 °C")]


def test_13_4_client_accepts_any_implementation():
    class FakeSensor(TemperatureSensor):
        def celsius(self):
            return 20

    class FakeLogger(Logger):
        def __init__(self):
            self.messages = []

        def log(self, msg):
            self.messages.append(msg)

    logger = FakeLogger()
    assert report(FakeSensor(), logger) == 20
    assert logger.messages == ["Температура: 20.0 °C"]


def test_13_4_invalid_arguments():
    with pytest.raises(TypeError):
        LegacySensorAdapter(object())
    with pytest.raises(TypeError):
        OldLoggerAdapter(object())
    with pytest.raises(TypeError):
        OldLoggerAdapter(OldLogger()).log(123)


# --------------------------------------------------------------- 13.5 Decorator
def test_13_5_base_beverages():
    assert (Espresso().description(), Espresso().cost()) == ("Еспресо", 40)
    assert (Tea().description(), Tea().cost()) == ("Чай", 30)


def test_13_5_decorated_description_and_cost():
    drink = Caramel(Milk(Espresso()))
    assert drink.description() == "Еспресо, молоко, карамель"
    assert drink.cost() == 40 + 10 + 15


def test_13_5_any_order_gives_same_cost():
    a = Milk(Sugar(Caramel(Tea())))
    b = Caramel(Milk(Sugar(Tea())))
    assert a.cost() == b.cost() == 60
    assert a.description() != b.description()  # порядок видно в описі


def test_13_5_double_sugar():
    drink = Sugar(Sugar(Tea()))
    assert drink.cost() == 40
    assert drink.description() == "Чай, цукор, цукор"


def test_13_5_many_repeated_applications():
    drink = Tea()
    for _ in range(5):
        drink = Sugar(drink)
    assert drink.cost() == 30 + 5 * 5


def test_13_5_new_decorator_without_changing_existing_code():
    class Cinnamon(AddOn):
        NAME = "кориця"
        PRICE = 8

    drink = Cinnamon(Milk(Espresso()))
    assert isinstance(drink, Beverage)
    assert drink.cost() == 58


@pytest.mark.parametrize("bad", [None, "кава", 5, Espresso])
def test_13_5_cannot_wrap_non_beverage(bad):
    with pytest.raises(TypeError):
        Milk(bad)


# ---------------------------------------------------------------- 13.6 Strategy
STRATEGIES = [BubbleSort, InsertionSort, MergeSort]


@pytest.mark.parametrize("strategy", STRATEGIES)
@pytest.mark.parametrize(
    "data",
    [[], [1], [3, 1, 2], [2, 2, 1], [5, 4, 3, 2, 1], [1, 2, 3], [-1, 3, -5, 0], [1, 1, 1]],
)
def test_13_6_sorts_correctly(strategy, data):
    assert Sorter(strategy()).sort(data) == sorted(data)


@pytest.mark.parametrize("strategy", STRATEGIES)
def test_13_6_does_not_mutate_input(strategy):
    data = [3, 1, 2]
    Sorter(strategy()).sort(data)
    assert data == [3, 1, 2]


@pytest.mark.parametrize("strategy", STRATEGIES)
def test_13_6_sorts_are_stable(strategy):
    data = [(1, "a"), (0, "b"), (1, "c"), (0, "d")]
    result = strategy().sort(data, less=lambda x, y: x[0] < y[0])
    assert result == [(0, "b"), (0, "d"), (1, "a"), (1, "c")]


def test_13_6_strategy_can_be_changed_at_runtime():
    sorter = Sorter(BubbleSort())
    first = sorter.sort([3, 1, 2])
    sorter.set_strategy(MergeSort())
    assert sorter.sort([3, 1, 2]) == first == [1, 2, 3]


def test_13_6_counting_strategy():
    counter = ComparisonCounter(BubbleSort())
    assert Sorter(counter).sort([1, 2, 3, 4]) == [1, 2, 3, 4]
    assert counter.comparisons == 3  # уже відсортований: один прохід
    counter.reset()
    assert counter.comparisons == 0


def test_13_6_counting_insertion_and_merge_on_sorted_input():
    insertion, merge = ComparisonCounter(InsertionSort()), ComparisonCounter(MergeSort())
    Sorter(insertion).sort([1, 2, 3, 4])
    Sorter(merge).sort([1, 2, 3, 4])
    assert insertion.comparisons == 3
    assert merge.comparisons == 4


def test_13_6_counting_empty_and_single():
    counter = ComparisonCounter(MergeSort())
    Sorter(counter).sort([])
    Sorter(counter).sort([7])
    assert counter.comparisons == 0


def test_13_6_reverse_input_needs_more_comparisons():
    best, worst = ComparisonCounter(InsertionSort()), ComparisonCounter(InsertionSort())
    Sorter(best).sort([1, 2, 3, 4, 5])
    Sorter(worst).sort([5, 4, 3, 2, 1])
    assert worst.comparisons > best.comparisons


def test_13_6_new_strategy_without_changing_sorter():
    class ReverseSort(SortStrategy):
        def sort(self, items, less=lambda a, b: a < b):
            return MergeSort().sort(items, lambda a, b: less(b, a))

    assert Sorter(ReverseSort()).sort([1, 3, 2]) == [3, 2, 1]


def test_13_6_invalid_strategy():
    with pytest.raises(TypeError):
        Sorter("bubble")
    with pytest.raises(TypeError):
        Sorter(BubbleSort()).set_strategy(None)
    with pytest.raises(TypeError):
        ComparisonCounter("x")


# ----------------------------------------------------------------- 13.7 Observer
def test_13_7_logger_records_history():
    stock, logger = Stock("AAPL", 100), PriceLogger()
    stock.attach(logger)
    stock.price = 110
    stock.price = 105
    assert logger.history() == (("AAPL", 100, 110), ("AAPL", 110, 105))


def test_13_7_alert_only_strictly_above_threshold():
    stock, alert = Stock("AAPL", 100), AlertObserver(120)
    stock.attach(alert)
    stock.price = 120  # рівно поріг: сповіщення немає
    assert alert.alerts() == ()
    stock.price = 121
    assert alert.alerts() == ("AAPL: 121 > 120",)


def test_13_7_detach_stops_notifications():
    stock, logger = Stock("AAPL", 1), PriceLogger()
    stock.attach(logger)
    stock.price = 2
    stock.detach(logger)
    stock.price = 3
    assert len(logger.history()) == 1


def test_13_7_same_price_does_not_notify():
    stock, logger = Stock("AAPL", 1), PriceLogger()
    stock.attach(logger)
    stock.price = 1
    assert logger.history() == ()


def test_13_7_all_observers_are_notified():
    stock = Stock("AAPL", 1)
    a, b = PriceLogger(), PriceLogger()
    stock.attach(a)
    stock.attach(b)
    stock.price = 2
    assert a.history() == b.history() == (("AAPL", 1, 2),)


def test_13_7_observer_may_detach_itself_during_update():
    stock = Stock("AAPL", 1)
    log = PriceLogger()

    class OneShot(Observer):
        def update(self, symbol, old_price, new_price):
            stock.detach(self)

    stock.attach(OneShot())
    stock.attach(log)
    stock.price = 2
    stock.price = 3
    assert len(log.history()) == 2


def test_13_7_invalid_usage():
    stock, logger = Stock("AAPL", 1), PriceLogger()
    with pytest.raises(ValueError):
        stock.detach(logger)  # не підписаний
    stock.attach(logger)
    with pytest.raises(ValueError):
        stock.attach(logger)  # дубль
    with pytest.raises(TypeError):
        stock.attach("не підписник")
    with pytest.raises(ValueError):
        stock.price = -1
    with pytest.raises(TypeError):
        stock.price = "10"
    with pytest.raises(ValueError):
        Stock("", 1)
    assert stock.price == 1  # некоректна ціна не змінила стан


def test_13_7_zero_price_is_valid():
    stock = Stock("AAPL", 0)
    stock.price = 0
    assert stock.price == 0


# ----------------------------------------------------------------- 13.8 Command
def test_13_8_execute_insert_and_delete():
    editor = TextEditor()
    history = History(editor)
    history.execute(InsertCommand(0, "Hello"))
    history.execute(InsertCommand(5, " world"))
    assert editor.content() == "Hello world"
    history.execute(DeleteCommand(0, 6))
    assert editor.content() == "world"


def test_13_8_undo_and_redo():
    editor = TextEditor()
    history = History(editor)
    history.execute(InsertCommand(0, "abc"))
    history.execute(DeleteCommand(1, 1))
    assert editor.content() == "ac"
    assert history.undo() is True
    assert editor.content() == "abc"
    assert history.undo() is True
    assert editor.content() == ""
    assert history.redo() is True
    assert editor.content() == "abc"
    assert history.redo() is True
    assert editor.content() == "ac"


def test_13_8_undo_redo_on_empty_history():
    history = History(TextEditor())
    assert history.undo() is False
    assert history.redo() is False


def test_13_8_new_command_clears_redo():
    editor = TextEditor()
    history = History(editor)
    history.execute(InsertCommand(0, "a"))
    history.undo()
    history.execute(InsertCommand(0, "b"))
    assert history.redo() is False
    assert editor.content() == "b"


def test_13_8_insert_at_boundaries():
    editor = TextEditor("bc")
    history = History(editor)
    history.execute(InsertCommand(0, "a"))
    history.execute(InsertCommand(3, "d"))
    assert editor.content() == "abcd"


def test_13_8_delete_whole_text_and_undo():
    editor = TextEditor("abc")
    history = History(editor)
    history.execute(DeleteCommand(0, 3))
    assert editor.content() == ""
    history.undo()
    assert editor.content() == "abc"


def test_13_8_failed_command_is_not_recorded():
    editor = TextEditor("abc")
    history = History(editor)
    with pytest.raises(ValueError):
        history.execute(InsertCommand(10, "x"))
    with pytest.raises(ValueError):
        history.execute(DeleteCommand(2, 5))
    assert editor.content() == "abc"
    assert history.undo() is False


@pytest.mark.parametrize("pos", [-1, 1.5, "0", True])
def test_13_8_invalid_position(pos):
    with pytest.raises(ValueError):
        InsertCommand(pos, "x")
    with pytest.raises(ValueError):
        DeleteCommand(pos, 1)


def test_13_8_invalid_text_and_length():
    with pytest.raises(ValueError):
        InsertCommand(0, "")
    with pytest.raises(ValueError):
        DeleteCommand(0, 0)
    with pytest.raises(TypeError):
        TextEditor(5)


# ------------------------------------------------------------------- 13.9 State
def test_13_9_happy_path():
    order = Order()
    assert order.state_name() == "New"
    order.pay()
    assert order.state_name() == "Paid"
    order.ship()
    assert order.state_name() == "Shipped"
    order.deliver()
    assert order.state_name() == "Delivered"


@pytest.mark.parametrize("steps", [[], ["pay"]])
def test_13_9_cancel_allowed_from_new_and_paid(steps):
    order = Order()
    for step in steps:
        getattr(order, step)()
    order.cancel()
    assert order.state_name() == "Cancelled"


@pytest.mark.parametrize("steps", [["pay", "ship"], ["pay", "ship", "deliver"]])
def test_13_9_cancel_forbidden_after_shipping(steps):
    order = Order()
    for step in steps:
        getattr(order, step)()
    before = order.state_name()
    with pytest.raises(InvalidTransition):
        order.cancel()
    assert order.state_name() == before  # стан не змінився


@pytest.mark.parametrize(
    "action", ["ship", "deliver"]
)
def test_13_9_cannot_skip_states(action):
    order = Order()
    with pytest.raises(InvalidTransition):
        getattr(order, action)()
    assert order.state_name() == "New"


def test_13_9_cannot_repeat_transition():
    order = Order()
    order.pay()
    with pytest.raises(InvalidTransition):
        order.pay()


def test_13_9_final_states_are_terminal():
    cancelled = Order()
    cancelled.cancel()
    delivered = Order()
    delivered.pay(), delivered.ship(), delivered.deliver()
    for order in (cancelled, delivered):
        for action in ("pay", "ship", "deliver", "cancel"):
            with pytest.raises(InvalidTransition):
                getattr(order, action)()


def test_13_9_new_state_without_changing_existing_code():
    from patterns.task_13_9 import CancelledState, PaidState

    class OnHold(OrderState):
        name = "OnHold"

        def pay(self, order):
            order._set_state(PaidState())

        def cancel(self, order):
            order._set_state(CancelledState())

    order = Order(OnHold())
    assert order.state_name() == "OnHold"
    with pytest.raises(InvalidTransition):
        order.ship()
    order.pay()
    assert order.state_name() == "Paid"


def test_13_9_invalid_initial_state():
    with pytest.raises(TypeError):
        Order("New")
    assert Order(NewState()).state_name() == "New"


# -------------------------------------------------------------- 13.10 Магазин
@pytest.fixture
def shop():
    factory = ProductFactory()
    return factory, factory.create("book", "Кобзар", 100), factory.create("electronics", "Телефон", 1000)


def test_13_10_factory_creates_kinds_with_different_vat(shop):
    _, book, phone = shop
    assert isinstance(book, Book) and isinstance(phone, Electronics)
    assert book.price_with_vat() == 109.0
    assert phone.price_with_vat() == 1200.0


def test_13_10_factory_errors():
    factory = ProductFactory()
    with pytest.raises(ValueError):
        factory.create("furniture", "Стіл", 10)
    with pytest.raises(ValueError):
        factory.create("book", "", 10)
    with pytest.raises(ValueError):
        factory.create("book", "Книга", -1)
    with pytest.raises(TypeError):
        factory.register("bad", int)
    with pytest.raises(ValueError):
        factory.register("book", Book)


def test_13_10_cart_totals_and_empty_cart(shop):
    _, book, phone = shop
    cart = Cart()
    assert cart.subtotal() == 0 and cart.total() == 0
    cart.add(book)
    cart.add(phone)
    assert cart.subtotal() == 1309.0
    assert cart.total() == 1309.0  # без знижки


def test_13_10_listeners_get_events(shop):
    _, book, phone = shop
    cart, logger = Cart(), CartLogger()
    cart.attach(logger)
    cart.add(book)
    cart.add(phone)
    cart.remove(book)
    assert logger.events() == (("added", book), ("added", phone), ("removed", book))


def test_13_10_detached_listener_gets_nothing(shop):
    _, book, _ = shop
    cart, logger = Cart(), CartLogger()
    cart.attach(logger)
    cart.detach(logger)
    cart.add(book)
    assert logger.events() == ()


def test_13_10_cart_errors(shop):
    _, book, _ = shop
    cart = Cart()
    with pytest.raises(ValueError):
        cart.remove(book)  # його немає
    with pytest.raises(TypeError):
        cart.add("книга")
    with pytest.raises(TypeError):
        cart.attach("слухач")
    with pytest.raises(ValueError):
        cart.detach(CartLogger())
    with pytest.raises(TypeError):
        cart.set_discount(0.1)


def test_13_10_discount_strategies(shop):
    _, book, phone = shop
    cart = Cart()
    cart.add(book)
    cart.add(phone)
    cart.set_discount(PercentDiscount(10))
    assert cart.total() == 1178.1
    cart.set_discount(FixedDiscount(309))
    assert cart.total() == 1000.0
    cart.set_discount(FixedDiscount(5000))  # знижка більша за суму
    assert cart.total() == 0
    cart.set_discount(NoDiscount())
    assert cart.total() == 1309.0


def test_13_10_gift_wrap_decorator(shop):
    _, book, phone = shop
    cart = Cart()
    cart.add(book)
    cart.add(phone)
    cart.set_discount(GiftWrap(PercentDiscount(10), fee=30))
    assert cart.total() == 1208.1
    cart.set_discount(GiftWrap(NoDiscount()))  # пакування поверх «без знижки»
    assert cart.total() == 1329.0
    cart.set_discount(GiftWrap(GiftWrap(NoDiscount(), 10), 5))  # декоратор поверх декоратора
    assert cart.total() == 1324.0


def test_13_10_gift_wrap_is_free_for_empty_cart():
    assert Cart(GiftWrap(NoDiscount(), 30)).total() == 0


def test_13_10_discount_validation():
    for bad in (-1, 101):
        with pytest.raises(ValueError):
            PercentDiscount(bad)
    with pytest.raises(ValueError):
        FixedDiscount(-5)
    with pytest.raises(TypeError):
        GiftWrap("знижка")
    with pytest.raises(ValueError):
        GiftWrap(NoDiscount(), fee=-1)
    assert PercentDiscount(0).apply(100) == 100
    assert PercentDiscount(100).apply(100) == 0


def test_13_10_history_undo_redo_add(shop):
    _, book, phone = shop
    cart = Cart()
    history = ShopHistory(cart)
    history.execute(AddToCart(book))
    history.execute(AddToCart(phone))
    assert cart.items() == (book, phone)
    history.undo()
    assert cart.items() == (book,)
    history.redo()
    assert cart.items() == (book, phone)


def test_13_10_undo_remove_restores_position(shop):
    factory, book, phone = shop
    tv = factory.create("electronics", "Телевізор", 500)
    cart = Cart()
    history = ShopHistory(cart)
    for product in (book, phone, tv):
        history.execute(AddToCart(product))
    history.execute(RemoveFromCart(phone))
    assert cart.items() == (book, tv)
    history.undo()
    assert cart.items() == (book, phone, tv)  # на своєму місці
    history.redo()
    assert cart.items() == (book, tv)


def test_13_10_history_events_reach_listeners(shop):
    _, book, _ = shop
    cart, logger = Cart(), CartLogger()
    cart.attach(logger)
    history = ShopHistory(cart)
    history.execute(AddToCart(book))
    history.undo()
    assert [event for event, _ in logger.events()] == ["added", "removed"]


def test_13_10_history_edge_cases(shop):
    _, book, _ = shop
    cart = Cart()
    history = ShopHistory(cart)
    assert history.undo() is False and history.redo() is False
    with pytest.raises(ValueError):
        history.execute(RemoveFromCart(book))  # у кошику його немає
    assert history.undo() is False  # невдала команда не записалась
    history.execute(AddToCart(book))
    history.undo()
    history.execute(AddToCart(book))
    assert history.redo() is False  # нова команда очистила redo


def test_13_10_total_changes_after_undo(shop):
    _, book, phone = shop
    cart = Cart(PercentDiscount(10))
    history = ShopHistory(cart)
    history.execute(AddToCart(book))
    history.execute(AddToCart(phone))
    assert cart.total() == 1178.1
    history.undo()
    assert cart.total() == 98.1


def test_13_10_extension_without_changing_existing_code(shop):
    factory, _, _ = shop
    from patterns.task_13_10 import DiscountStrategy, Product

    class Food(Product):
        VAT_RATE = 0.07

    class HalfPrice(DiscountStrategy):
        def apply(self, amount):
            return round(amount / 2, 2)

    class Counter(CartListener):
        def __init__(self):
            self.count = 0

        def on_event(self, event, product):
            self.count += 1

    factory.register("food", Food)
    cart, counter = Cart(HalfPrice()), Counter()
    cart.attach(counter)
    cart.add(factory.create("food", "Хліб", 100))
    assert cart.subtotal() == 107.0
    assert cart.total() == 53.5
    assert counter.count == 1


# --------------------------------------------------- main() кожного модуля
@pytest.mark.parametrize("n", range(1, 11))
def test_main_demos_run(n):
    importlib.import_module(f"patterns.task_13_{n}").main()

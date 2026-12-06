"""Задача 6.6: ситуативний поліморфізм через functools.singledispatch."""
from functools import singledispatch


@singledispatch
def describe(x):
    """Опис значення залежно від його типу (за замовчуванням — назва типу)."""
    return f"object of type {type(x).__name__}"


@describe.register(bool)
def _(x):
    return f"boolean {x}"


@describe.register(int)
def _(x):
    return f"integer {x} ({'even' if x % 2 == 0 else 'odd'})"


@describe.register(float)
def _(x):
    return f"float {x:.2f}"


@describe.register(str)
def _(x):
    return f"string of length {len(x)}: {x!r}"


@describe.register(list)
def _(x):
    return f"list of {len(x)} items"


@describe.register(dict)
def _(x):
    return f"dict with {len(x)} keys"


def _is_number(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool)


@singledispatch
def _combine(first, rest):
    raise TypeError(f"unsupported argument type: {type(first).__name__}")


@_combine.register(int)
@_combine.register(float)
def _combine_numbers(first, rest):
    if isinstance(first, bool) or not all(_is_number(a) for a in rest):
        raise TypeError("cannot mix numbers with other types")
    return first + sum(rest)


@_combine.register(str)
def _combine_strings(first, rest):
    if not all(isinstance(a, str) for a in rest):
        raise TypeError("cannot mix strings with other types")
    return first + "".join(rest)


class Calculator:
    """Калькулятор: числа складає, рядки склеює."""

    def add(self, *args):
        """Сума чисел або конкатенація рядків; без аргументів повертає 0."""
        if not args:
            return 0
        return _combine(args[0], args[1:])

import pytest
from lab5.animals import Animal, Dog, Cat, Cow


def test_speak_per_subclass():
    assert Dog("Rex").speak() == "Woof!"
    assert Cat("Tom").speak() == "Meow!"
    assert Cow("Burenka").speak() == "Moo!"


def test_intro_uses_speak_of_subclass():
    assert Cat("Tom").intro() == "Tom says Meow!"


def test_dog_intro_extends_base():
    assert Dog("Rex", "husky").intro() == "Rex says Woof! (breed: husky)"


def test_cow_intro_extends_base():
    assert Cow("B", 12).intro().startswith("B says Moo!")
    assert "12 l" in Cow("B", 12).intro()


@pytest.mark.parametrize("cls", [Dog, Cat, Cow])
def test_isinstance_animal(cls):
    assert isinstance(cls("X"), Animal)


def test_dog_is_not_cat():
    assert not isinstance(Dog("X"), Cat)


def test_super_init_sets_name():
    assert Dog("  Rex ").name == "Rex"


def test_base_speak_not_implemented():
    with pytest.raises(NotImplementedError):
        Animal("Generic").speak()


def test_base_intro_not_implemented():
    with pytest.raises(NotImplementedError):
        Animal("Generic").intro()


@pytest.mark.parametrize("bad", ["", "   ", None, 5])
def test_invalid_name(bad):
    with pytest.raises(ValueError):
        Dog(bad)


def test_cow_zero_milk_boundary():
    assert Cow("B", 0).milk_liters == 0


def test_cow_negative_milk():
    with pytest.raises(ValueError):
        Cow("B", -1)


def test_cat_indoor_must_be_bool():
    with pytest.raises(ValueError):
        Cat("Tom", indoor="yes")

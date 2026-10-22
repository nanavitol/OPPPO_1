"""Тесты методов добавления (add) и удаления (rem)."""
import pytest

from classes.books import Language
from classes.fiction import Fiction
from classes.schoolbook import Schoolbook
from classes.scientific import Scientific
from methods.add import add
from methods.rem import rem


#ADD
def test_add_fict_success():
    container = []
    line = ["ADD", "FICT", "RU", "2020", "Жанр", "Автор"]
    add(line, container)

    assert len(container) == 1
    assert isinstance(container[0], Fiction)
    assert container[0].get_year() == 2020
    assert container[0].get_lang() == Language.RU


def test_add_school_success():
    container = []
    line = ["ADD", "SCHOOL", "RU", "2019", "Химия", "9"]
    add(line, container)

    assert len(container) == 1
    assert isinstance(container[0], Schoolbook)
    assert container[0].get_year() == 2019
    assert container[0].get_lang() == Language.RU


def test_add_sci_success():
    container = []
    line = ["ADD", "SCI", "RU", "2022", "Биология", "Дарвин"]
    add(line, container)

    assert len(container) == 1
    assert isinstance(container[0], Scientific)
    assert container[0].get_year() == 2022
    assert container[0].get_lang() == Language.RU


def test_add_unknown_book_type():
    container = []
    line = ["ADD", "lOl_type", "RU", "2020", "Тест", "Автор"]
    add(line, container)

    assert len(container) == 0


def test_add_invalid_language_raises_keyerror():
    container = []
    line = ["ADD", "FICT", "lOl_lang", "2020", "Жанр", "Автор"]
    with pytest.raises(KeyError):
        add(line, container)

    assert len(container) == 0


def test_add_invalid_year_type_raises_valueerror():
    container = []
    line = ["ADD", "FICT", "RU", "не число", "Жанр", "Автор"]
    with pytest.raises(ValueError):
        add(line, container)

    assert len(container) == 0


def test_add_school_invalid_grade_type_raises_valueerror():
    container = []
    line = ["ADD", "SCHOOL", "RU", "2020", "География", "не число"]
    with pytest.raises(ValueError):
        add(line, container)

    assert len(container) == 0


#REM
@pytest.fixture
def container():
    return [
        Fiction(Language.RU, 2010, "Жанр1", "Автор1"),
        Fiction(Language.RU, 2015, "Жанр2", "Автор2"),
        Fiction(Language.EN, 2020, "Жанр3", "Автор3"),
    ]


def test_rem_by_year_less_than(container):
    rem(["REM", "YEAR", "<", "2015"], container)

    assert len(container) == 2
    assert [b.get_year() for b in container] == [2015, 2020]


def test_rem_by_year_greater_than(container):
    rem(["REM", "YEAR", ">", "2015"], container)

    assert len(container) == 2
    assert [b.get_year() for b in container] == [2010, 2015]


def test_rem_by_year_equals(container):
    rem(["REM", "YEAR", "==", "2015"], container)

    assert len(container) == 2
    assert [b.get_year() for b in container] == [2010, 2020]


def test_rem_by_year_less_or_equal(container):
    rem(["REM", "YEAR", "<=", "2015"], container)

    assert len(container) == 1
    assert [b.get_year() for b in container] == [2020]


def test_rem_by_year_greater_or_equal(container):
    rem(["REM", "YEAR", ">=", "2015"], container)

    assert len(container) == 1
    assert [b.get_year() for b in container] == [2010]


def test_rem_by_year_invalid_operator(container):
    rem(["REM", "YEAR", "!=", "2015"], container)

    assert len(container) == 3
    assert [b.get_year() for b in container] == [2010, 2015, 2020]


def test_rem_by_language(container):
    rem(["REM", "LANG", "RU"], container)

    assert len(container) == 1
    assert container[0].get_lang() == Language.EN
    assert [b.get_year() for b in container] == [2020]


def test_rem_by_language_2(container):
    rem(["REM", "LANG", "FR"], container)

    assert len(container) == 3
    assert [b.get_year() for b in container] == [2010, 2015, 2020]
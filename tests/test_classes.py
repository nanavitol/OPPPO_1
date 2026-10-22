import pytest

from classes.books import Book, Language
from classes.fiction import Fiction
from classes.schoolbook import Schoolbook
from classes.scientific import Scientific


#Language
def test_language_enum_values():
    assert Language.RU.value == "русский"
    assert Language.RU.name == "RU"
    assert Language.ERROR.value == "пусто"


#Fiction
def test_fiction_success():
    book = Fiction(Language.RU, 2018, "Роман", "Толстой")

    assert book.get_lang() == Language.RU
    assert book.get_lang().value == "русский"
    assert book.get_year() == 2018


#Schoolbook
def test_schoolbook_success():
    book = Schoolbook(Language.RU, 2021, "Алгебра", 10)

    assert book.get_lang() == Language.RU
    assert book.get_year() == 2021


def test_schoolbook_valid_grades_1():
    book = Schoolbook(Language.RU, 2020, "Геометрия", 1)
    
    assert book.get_year() == 2020

def test_schoolbook_valid_grades_11():
    book = Schoolbook(Language.RU, 2020, "Геометрия", 11)
    
    assert book.get_year() == 2020


def test_schoolbook_invalid_grades_1():
    book = Schoolbook(Language.RU, 2020, "Геометрия", -11)
    
    assert book.get_year() == 2020

def test_schoolbook_invalid_grades_2():
    book = Schoolbook(Language.RU, 2020, "Геометрия", 100)
    
    assert book.get_year() == 2020

def test_schoolbook_invalid_grades_3():
    book = Schoolbook(Language.RU, 2020, "Геометрия", 0)
    
    assert book.get_year() == 2020


#Scientific
def test_scientific_success():
    book = Scientific(Language.EN, 2016, "физика", "автор")
    assert book.get_lang() == Language.EN
    assert book.get_year() == 2016


#Book
def test_book_invalid_years_1():
    book = Fiction(Language.RU, -1000, "Жанр", "Автор")
    
    assert book.get_year() == 0

def test_book_invalid_years_2():
    book = Fiction(Language.RU, 0, "Жанр", "Автор")
    
    assert book.get_year() == 0

def test_book_invalid_years_3():
    book = Fiction(Language.RU, 3000, "Жанр", "Автор")
    
    assert book.get_year() == 0

def test_book_valid_years():
    book = Fiction(Language.RU, 1000, "Жанр", "Автор")
    
    assert book.get_year() == 1000


def test_book_invalid_language_type():
    book = Fiction("lOl", 2020, "Жанр", "Автор")
    
    assert book.get_lang() == Language.ERROR
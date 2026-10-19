"""Модуль работы с книгами."""


from abc import ABC
from enum import Enum


class Language(Enum):
    """Перечисление языков"""
    RU = "русский"
    EN = "английский"
    FR = "французский"
    GE = "немецкий"
    IT = "итальянский"
    ERROR = "пусто"


class Book(ABC):
    """Базовый класс книги"""

    def __init__(self, lang: Language, year: int):
        if isinstance(lang, Language):
            self.__lang = lang
        else:
            print("неверный язык")
            self.__lang = Language.ERROR
        if int(year) > 0 and int(year) < 2027:
            self.__year = int(year)
        else:
            print("неверный год")
            self.__year = 0

    def get_lang(self):
        """Возвращает язык издания"""
        return self.__lang

    def get_year(self):
        """Возвращает год издания"""
        return self.__year

    def print_obj(self):
        """Выводит сведения о книге"""
        print(f"язык: {self.__lang}; год: {self.__year}")

    def __del__(self):
        pass

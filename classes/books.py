from abc import ABC, abstractmethod
from enum import Enum

class Language(Enum):
    RU = 'русский'
    EN = 'английский'
    FR = 'французский'
    GE = 'немецкий'
    ERROR = 'пусто'

class Book(ABC):
    def __init__(self, lang:Language, year:int):
        if isinstance(lang, Language):
            self.__lang=lang
        else:
            print ('неверный язык')
            self.__lang=Language.ERROR
        if int(year)>0 and int(year)<2027:
            self.__year=int(year)
        else:
            print('неверный год')
            self.__year = 0

    def get_lang(self):
        return self.__lang.name
    def get_year(self):
        return self.__year

    def print_obj(self):
            print(f'язык: {self.__lang}; год: {self.__year}')

    def __del__(self):
        pass
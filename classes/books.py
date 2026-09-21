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
        if year>0 and year<2027:
            self.__year=year
        else:
            print('неверный год')
            self.__year = 0
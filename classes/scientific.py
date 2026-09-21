from books import Book, Language

class Scientific(Book):
    def __init__(self, lang: Language, year: int, field:str, autor:str):
        super().__init__(lang, year)
        self.__field = field
        self.__autor = autor
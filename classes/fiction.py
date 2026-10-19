"""Модуль работы с книгами."""


from classes.books import Book, Language


class Fiction(Book):
    """Класс художественной книги"""

    def __init__(self, lang: Language, year: int, genre: str, autor: str):
        super().__init__(lang, year)
        self.__genre = genre
        self.__autor = autor

    def print_obj(self):
        """Выводит сведения о книге"""
        print(
            f"язык: {self.get_lang().value}; \
                год: {self.get_year()}, жанр: {self.__genre},\
                      автор: {self.__autor}"
        )

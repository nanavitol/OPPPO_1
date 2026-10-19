"""Модуль работы с книгами."""


from classes.books import Book, Language


class Scientific(Book):
    """Класс научной книги"""

    def __init__(self, lang: Language, year: int, field: str, autor: str):
        super().__init__(lang, year)
        self.__field = field
        self.__autor = autor

    def print_obj(self):
        """Выводит сведения о книге"""
        print(
            f"язык: {self.get_lang().value}; \
                год: {self.get_year()}, область науки: {self.__field}, \
                    автор: {self.__autor}"
        )

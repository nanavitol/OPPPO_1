"""Модуль работы с книгами."""


from classes.books import Book, Language


class Schoolbook(Book):
    """Класс школьного учебника"""

    def __init__(self, lang: Language, year: int, subject: str, grade: int):
        super().__init__(lang, year)
        self.__subject = subject

        if 0 < grade <= 11:
            self.__grade = grade
        else:
            print("неверный класс")
            self.__grade = 0

    def print_obj(self):
        """Выводит сведения об учебнике"""
        print(f"язык: {self.get_lang().value}; \
              год: {self.get_year()}, \
              предмет: {self.__subject}, \
                класс: {self.__grade}")

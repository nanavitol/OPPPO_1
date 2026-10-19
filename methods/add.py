"""Модуль работы с книгами."""


from classes.fiction import Fiction
from classes.schoolbook import Schoolbook
from classes.scientific import Scientific
from classes.books import Language


def add(line, container):
    """123"""
    if line[1] == "FICT":
        container.append(
            Fiction(Language[line[2]], int(line[3]), line[4], line[5])
        )
    elif line[1] == "SCHOOL":
        container.append(
            Schoolbook(Language[line[2]], int(line[3]), line[4], int(line[5]))
        )
    elif line[1] == "SCI":
        container.append(
            Scientific(Language[line[2]], int(line[3]), line[4], line[5])
        )
    else:
        print(f"ошибка парсинга строки {line[1]}")

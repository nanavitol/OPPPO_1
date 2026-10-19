"""Модуль работы с книгами."""
from classes.books import Book
from methods.add import add
from methods.rem import rem
from methods.print import print_obj

with open("input.txt", "r", encoding="utf-8") as file:

    container: list[Book] = []

    line_str = ""
    for line_str in file:
        line = line_str.strip().split(";")
        if line[0] == "ADD":
            add(line, container)
        elif line[0] == "REM":
            rem(line, container)
        elif line[0] == "PRINT":
            print_obj(container)
        else:
            print(f"неправильная строка: {line}")

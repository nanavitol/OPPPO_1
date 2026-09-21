from classes.fiction import Fiction
from classes.schoolbook import Schoolbook
from classes.scientific import Scientific
from classes.books import Language

'''
line[0] - команда REM
line[1] - по какому полю фильтруем year/language
line[2] - знак сравнения <, >, ==, <=, >=
line[3] - значение
==============================
REM;LANG;RU
=============================
REM;YEAR;<;2015
'''

def rem(line,container):
    if line[1] == 'YEAR':
        for obj in container.copy():
            if line[2] == "<":
                if obj.get_year() < int(line[3]):
                    container.remove(obj)
                    del obj

            elif line[2] == '>':
                if obj.get_year() > int(line[3]):
                    container.remove(obj)
                    del obj

            elif line[2] == '==':
                if obj.get_year() == int(line[3]):
                    container.remove(obj)
                    del obj

            elif line[2] == '<=':
                if obj.get_year() <= int(line[3]):
                    container.remove(obj)
                    del obj

            elif line[2] == '>=':
                if obj.get_year() >= int(line[3]):
                    container.remove(obj)
                    del obj

            else: print(f"неверное поле {line[2]}")

    elif line[1] == "LANG":
        for obj in container.copy():
            if obj.get_lang().name == line[2]:
                container.remove(obj)
                del obj
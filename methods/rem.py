"""Модуль работы с книгами."""


def rem(line, container):
    """123"""
    if line[1] == "YEAR":
        for obj in container.copy():
            if line[2] == "<":
                if obj.get_year() < int(line[3]):
                    container.remove(obj)
                    del obj

            elif line[2] == ">":
                if obj.get_year() > int(line[3]):
                    container.remove(obj)
                    del obj

            elif line[2] == "==":
                if obj.get_year() == int(line[3]):
                    container.remove(obj)
                    del obj

            elif line[2] == "<=":
                if obj.get_year() <= int(line[3]):
                    container.remove(obj)
                    del obj

            elif line[2] == ">=":
                if obj.get_year() >= int(line[3]):
                    container.remove(obj)
                    del obj

            else:
                print(f"неверное поле {line[2]}")

    elif line[1] == "LANG":
        for obj in container.copy():
            if obj.get_lang().name == line[2]:
                container.remove(obj)
                del obj

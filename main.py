from classes.books import *
from methods.add import add
from methods.rem import rem
from methods.print import print_obj


file = open('input.txt','r')

container = []

for line in file:
    line = line.strip().split(';')
    if line[0]=='ADD': add(line,container)
    elif line[0]=='REM' : rem(line,container)
    elif line[0]=='PRINT': print_obj(line,container)
    else: print(f'неправильная строка: {line}')

file.close()
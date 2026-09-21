from classes import *
from methods import *

file = open('input.txt','r')

for line in file:
    line = line.split(';')
    if line[1]=='ADD': add(line)
    elif line[1]=='REM' : rem(line)
    elif line[1]=='PRINT': print_obj(line)
    else: print(f'неправильная строка: {line}')
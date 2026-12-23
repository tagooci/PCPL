import sys
from math import isfinite, sqrt


def read_number(name, value=None):
    while True:
        if value is None:
            value = input(f'{name} = ')
        try:
            number = float(value)
            if isfinite(number):
                return number
        except ValueError:
            pass
        print(f'Введите действительное число для {name}')
        value = None


def real_roots(values):
    roots = set()
    for value in values:
        if value >= 0:
            root = sqrt(value)
            roots.update([root, -root])
    return sorted(roots)


def run(solve):
    args = sys.argv[1:]
    numbers = []
    for i, name in enumerate('ABC'):
        value = args[i] if i < len(args) else None
        numbers.append(read_number(name, value))

    a, b, c = numbers
    if a != 0:
        print('D =', b ** 2 - 4 * a * c)
    roots = solve(a, b, c)
    if roots is None:
        print('Подходит любое действительное число')
    elif roots:
        print('Корни:', *(f'{x:g}' for x in roots))
    else:
        print('Действительных корней нет')

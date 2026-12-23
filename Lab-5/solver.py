from math import sqrt


def real_roots(values):
    roots = set()
    for value in values:
        if value >= 0:
            root = sqrt(value)
            roots.update([root, -root])
    return sorted(roots)


def solve(a, b, c):
    if a == 0:
        if b == 0:
            return None if c == 0 else []
        return real_roots([-c / b])

    d = b ** 2 - 4 * a * c
    if d < 0:
        return []
    if d == 0:
        return real_roots([-b / (2 * a)])
    first = (-b - sqrt(d)) / (2 * a)
    second = (-b + sqrt(d)) / (2 * a)
    return real_roots([first, second])

from math import sqrt
from common import real_roots, run


def solve(a, b, c):
    match a, b, c:
        case 0, 0, 0:
            return None
        case 0, 0, _:
            return []
        case 0, _, _:
            return real_roots([-c / b])

    match b ** 2 - 4 * a * c:
        case d if d < 0:
            return []
        case 0:
            return real_roots([-b / (2 * a)])
        case d:
            return real_roots((-b + s * sqrt(d)) / (2 * a)
                              for s in (-1, 1))


if __name__ == '__main__':
    run(solve)

from dataclasses import dataclass
from math import sqrt
from common import real_roots, run


@dataclass
class Equation:
    a: float
    b: float
    c: float

    def discriminant(self):
        return self.b ** 2 - 4 * self.a * self.c

    def solve(self):
        if self.a == 0:
            if self.b == 0:
                return None if self.c == 0 else []
            return real_roots([-self.c / self.b])

        d = self.discriminant()
        if d < 0:
            return []
        middle = -self.b / (2 * self.a)
        offset = sqrt(d) / (2 * self.a)
        return real_roots([middle - offset, middle + offset])


if __name__ == '__main__':
    run(lambda a, b, c: Equation(a, b, c).solve())

from ring import Ring
from vector import Vector, new_vector


class Integers(Ring[int]):
    underlying_set = int

    def zero(self) -> int:
        return 0

    def one(self) -> int:
        return 1

    def addition(self, x: int, y: int) -> int:
        return x + y

    def multiplication(self, x: int, y: int) -> int:
        return x * y

    def opposite(self, x: int) -> int:
        return -x


Z = Integers()


def vector(*elements: int) -> Vector[int]:
    return new_vector(Z, *elements)

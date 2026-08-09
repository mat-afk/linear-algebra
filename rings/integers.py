from collections.abc import Mapping

from ring import Ring
from vector import Vector, new_vec, new_vector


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


def vec(*elements: int) -> Vector[int, int]:
    return new_vec(Z, *elements)


def vector[D](function: Mapping[D, int]) -> Vector[D, int]:
    return new_vector(Z, function)

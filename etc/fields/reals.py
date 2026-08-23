from collections.abc import Mapping

from field import Field
from vector import Vector, new_vec, new_vector


class Reals(Field[float]):
    def zero(self) -> float:
        return 0

    def one(self) -> float:
        return 1

    def addition(self, x: float, y: float) -> float:
        return x + y

    def multiplication(self, x: float, y: float) -> float:
        return x * y

    def opposite(self, x: float) -> float:
        return -x

    def inverse(self, x: float) -> float:
        return 1 / x


R = Reals()


def vec(*elements: float) -> Vector[int, float]:
    return new_vec(R, *elements)


def vector[D](function: Mapping[D, float]) -> Vector[D, float]:
    return new_vector(R, function)

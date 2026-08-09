from field import Field
from vector import Vector, new_vector


class Reals(Field[float]):
    underlying_set = float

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


def vector(*elements: float) -> Vector[float]:
    return new_vector(R, *elements)

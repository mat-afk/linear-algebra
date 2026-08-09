from collections.abc import Mapping

from field import Field
from vector import Vector, new_vec, new_vector


class Zp(Field[int]):
    def __init__(self, p: int):
        if p < 2:
            raise ValueError("p must be >= 2")

        if not self._is_prime(p):
            raise ValueError("p must be prime")

        self.p = p

    @staticmethod
    def _is_prime(n: int) -> bool:
        if n < 2:
            return False

        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                return False

        return True

    def zero(self) -> int:
        return 0

    def one(self) -> int:
        return 1

    def addition(self, x: int, y: int) -> int:
        return (x + y) % self.p

    def multiplication(self, x: int, y: int) -> int:
        return (x * y) % self.p

    def opposite(self, x: int) -> int:
        return (-x) % self.p

    def inverse(self, x: int) -> int:
        if x % self.p == 0:
            raise ZeroDivisionError("zero has no multiplicative inverse")

        return pow(x, self.p - 2, self.p)

    def vector[D](self, function: Mapping[D, int]) -> Vector[D, int]:
        return new_vector(self, function)

    def vec(self, *elements: int) -> Vector[int, int]:
        return new_vec(self, *elements)

GF2 = Zp(2)
GALOIS = {2: GF2}

def GF(p: int) -> Zp:
    return GALOIS[p]

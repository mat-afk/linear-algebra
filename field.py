from abc import ABC, abstractmethod
from typing import TypeVar

from ring import Ring

T = TypeVar("T")

class Field(Ring[T], ABC):

    @abstractmethod
    def inverse(self, x: T) -> T: ...

    def division(self, x: T, y: T) -> T:
        if y == self.zero():
            raise ZeroDivisionError()

        return self.multiplication(x, self.inverse(y))


class Reals(Field[float]):
    def zero(self) -> float: return 0
    def one(self) -> float: return 1
    def addition(self, x: float, y: float) -> float: return x + y
    def multiplication(self, x: float, y: float) -> float: return x * y
    def opposite(self, x: float) -> float: return -x
    def inverse(self, x: float) -> float: return 1 / x


R = Reals()

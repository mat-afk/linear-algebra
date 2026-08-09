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

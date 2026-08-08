from abc import ABC, abstractmethod
from typing import Generic, TypeVar

T = TypeVar("T")

class Ring(ABC, Generic[T]):

    @abstractmethod
    def zero(self) -> T: ...

    @abstractmethod
    def one(self) -> T: ...

    @abstractmethod
    def addition(self, x: T, y: T) -> T: ...

    @abstractmethod
    def multiplication(self, x: T, y: T) -> T: ...

    @abstractmethod
    def opposite(self, x: T) -> T: ...

    def subtraction(self, x: T, y: T) -> T:
        return self.addition(x, self.opposite(y))


class Integers(Ring[int]):
    def zero(self) -> int: return 0
    def one(self) -> int: return 1
    def addition(self, x: int, y: int) -> int: return x + y
    def multiplication(self, x: int, y: int) -> int: return x * y
    def opposite(self, x: int) -> int: return -x


Z = Integers()

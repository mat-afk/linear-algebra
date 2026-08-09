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

    def is_zero(self, x: T) -> bool:
        return x == self.zero()


def assert_same(some: Ring, another: Ring):
    if some is not another:
        raise ValueError()

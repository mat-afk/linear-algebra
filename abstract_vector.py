from __future__ import annotations

from collections.abc import Callable, Mapping
from typing import Generic, TypeVar

from function import Function
from ring import Ring

I = TypeVar("I")
T = TypeVar("T")

class AbstractVector(Generic[I, T]):
    def __init__(self, ring: Ring[T], function: Callable[[I], T] | Mapping[I, T]):
        self.function = Function[I, T](function, ring.zero())
        self.ring = ring

    def __call__(self, index: I) -> T:
        return self.function(index)

    def __add__(self, other: AbstractVector[I, T]) -> AbstractVector[I, T]:
        self.__assert_same_ring(other)

        return AbstractVector(self.ring, lambda i: self.ring.addition(self(i), other(i)))

    def __neg__(self) -> AbstractVector[I, T]:
        return AbstractVector(self.ring, lambda i: self.ring.opposite(self(i)))

    def __sub__(self, other: AbstractVector[I, T]) -> AbstractVector[I, T]:
        self.__assert_same_ring(other)

        return AbstractVector(self.ring, lambda i: self.ring.subtraction(self(i), other(i)))

    def __mul__(self, scalar: T) -> AbstractVector[I, T]:
        return AbstractVector(self.ring, lambda i: self.ring.multiplication(scalar, self(i)))

    def __rmul__(self, scalar: T) -> AbstractVector[I, T]:
        return self.__mul__(scalar)

    def __assert_same_ring(self, other: AbstractVector[I, T]) -> None:
        if self.ring is not other.ring:
            raise ValueError()

    def __str__(self):
        return f"({', '.join(str(self(i)) for i in self.function.domain)})"

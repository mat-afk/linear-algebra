from __future__ import annotations

from collections.abc import Callable, Mapping
from typing import Generic, TypeVar

from function import Function
from ring import Ring

I = TypeVar("I")
R = TypeVar("R")

class Vector(Generic[I, R]):
    def __init__(self, ring: Ring[R], function: Callable[[I], R] | Mapping[I, R]):
        self.function = Function[I, R](function, ring.zero())
        self.ring = ring

    def __call__(self, index: I) -> R:
        return self.function(index)

    def __add__(self, other: Vector[I, R]) -> Vector[I, R]:
        self.__assert_same_ring(other)

        return Vector(self.ring, lambda i: self.ring.addition(self(i), other(i)))

    def __neg__(self) -> Vector[I, R]:
        return Vector(self.ring, lambda i: self.ring.opposite(self(i)))

    def __sub__(self, other: Vector[I, R]) -> Vector[I, R]:
        self.__assert_same_ring(other)

        return Vector(self.ring, lambda i: self.ring.subtraction(self(i), other(i)))

    def __mul__(self, scalar: R) -> Vector[I, R]:
        return Vector(self.ring, lambda i: self.ring.multiplication(scalar, self(i)))

    def __rmul__(self, scalar: R) -> Vector[I, R]:
        return self.__mul__(scalar)

    def __assert_same_ring(self, other: Vector[I, R]) -> None:
        if self.ring is not other.ring:
            raise ValueError()

    def __str__(self):
        return f"({', '.join(str(self(i)) for i in self.function.domain)})"

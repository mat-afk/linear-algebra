from __future__ import annotations

from collections.abc import Mapping
from typing import TypeVar

from abstract_vector import AbstractVector
from function import Function
from ring import Ring

T = TypeVar("T")


class Vector(AbstractVector[int, T]):
    def __init__(self, ring: Ring[T], function: Mapping[int, T] | tuple[T]):
        if isinstance(function, tuple):
            self.function = Function[int, T](dict(enumerate(function)), ring.zero())
        else:
            self.function = Function[int, T](function, ring.zero())
        self.ring = ring

    def __call__(self, index: int) -> T:
        return self.function(index)

    def __add__(self, other: AbstractVector[int, T]) -> AbstractVector[int, T]:
        self.__assert_same_ring(other)

        return Vector(
            self.ring,
            {
                i: self.ring.addition(self(i), other(i))
                for i in range(len(self.function.domain))
            },
        )

    def __neg__(self) -> AbstractVector[int, T]:
        return Vector(
            self.ring,
            {i: self.ring.opposite(self(i)) for i in range(len(self.function.domain))},
        )

    def __sub__(self, other: AbstractVector[int, T]) -> AbstractVector[int, T]:
        self.__assert_same_ring(other)

        return Vector(
            self.ring,
            {
                i: self.ring.subtraction(self(i), other(i))
                for i in range(len(self.function.domain))
            },
        )

    def __mul__(self, scalar: T) -> AbstractVector[int, T]:
        return Vector(
            self.ring,
            {
                i: self.ring.multiplication(scalar, self(i))
                for i in range(len(self.function.domain))
            },
        )

    def dot(self, other: Vector[T]) -> T:
        self.__assert_same_ring(other)

        sum = self.ring.zero()

        for i in range(len(self.function.domain)):
            p = self.ring.multiplication(self(i), other(i))
            sum = self.ring.addition(sum, p)

        return sum

    def __assert_same_ring(self, other: AbstractVector[int, T]) -> None:
        if self.ring is not other.ring:
            raise ValueError()

    def __str__(self):
        return f"({', '.join(str(self(i)) for i in self.function.domain)})"


def new_vector[V](ring: Ring[V], *elements: V) -> Vector[V]:
    return Vector(ring, tuple[V](elements))

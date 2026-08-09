from __future__ import annotations

from collections.abc import Callable, Mapping
from math import sqrt
from typing import overload

from ring import Ring


class Vector[D, F]:
    def __init__(self, ring: Ring[F], function: Mapping[D, F]) -> None:
        self.ring = ring
        self.function = function

    @property
    def domain(self) -> set[D]:
        return set(self.function.keys())

    def image(self) -> set[F]:
        return set(self.function.values())

    def build(self, builder: Callable[[D], F]):
        return Vector(self.ring, {d: builder(d) for d in self.domain})

    def __call__(self, pre_image: D) -> F:
        return self.function[pre_image]

    def __getitem__(self, pre_image: D) -> F:
        return self.function[pre_image]

    def __add__(self, other: Vector[D, F]) -> Vector[D, F]:
        self._check_compatibility(other)

        return self.build(lambda d: self.ring.addition(self(d), other(d)))

    def __sub__(self, other: Vector[D, F]) -> Vector[D, F]:
        self._check_compatibility(other)

        return self.build(lambda d: self.ring.subtraction(self(d), other(d)))

    def __neg__(self) -> Vector[D, F]:
        return self.build(lambda d: self.ring.opposite(self(d)))

    @overload
    def __mul__(self, other: F) -> Vector[D, F]: ...

    @overload
    def __mul__(self, other: Vector[D, F]) -> F: ...

    def __mul__(self, other):
        if isinstance(other, Vector):
            return self.dot(other)

        return self.build(lambda d: self.ring.multiplication(other, self(d)))

    def __rmul__(self, other: F | Vector[D, F]) -> Vector[D, F] | F:
        return self.__mul__(other)

    def dot(self, other: Vector[D, F]) -> F:
        self._check_compatibility(other)

        scalar = self.ring.zero()

        for d in self.domain:
            p = self.ring.multiplication(self(d), other(d))
            scalar = self.ring.addition(scalar, p)

        return scalar

    def _check_compatibility(self, other: Vector[D, F]) -> None:
        if self.ring is not other.ring or self.domain != other.domain:
            raise ValueError("vectors must have the same domain")

    def __str__(self):
        return f"({', '.join(str(self(d)) for d in self.domain)})"


def new_vec[F](ring: Ring[F], *elements: F) -> Vector[int, F]:
    return Vector(ring, dict(enumerate(elements)))


def new_vector[D, F](ring: Ring[F], function: Mapping[D, F]) -> Vector[D, F]:
    return Vector(ring, function)


def norm[D](vector: Vector[D, float]) -> float:
    return sqrt(vector.dot(vector))

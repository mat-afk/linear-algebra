from __future__ import annotations

from collections.abc import Callable, Mapping
from math import acos, sqrt
from typing import overload

from field import Field
from ring import Ring


class Vector[D, F]:
    def __init__(self, ring: Ring[F], function: Mapping[D, F]) -> None:
        self.ring = ring
        self.function = function

    @property
    def domain(self) -> set[D]:
        return set(self.function.keys())

    @property
    def image(self) -> set[F]:
        return set(self.function.values())

    def build(self, builder: Callable[[D], F]) -> Vector[D, F]:
        return Vector(self.ring, {d: builder(d) for d in self.domain})

    def null(self) -> Vector[D, F]:
        return self.build(lambda d: self.ring.zero())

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

    @overload
    def __rmul__(self, other: F) -> Vector[D, F]: ...

    @overload
    def __rmul__(self, other: Vector[D, F]) -> F: ...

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


def linear_combination[D, F](
    vectors_to_alphas: Mapping[Vector[D, F], F],
) -> Vector[D, F]:
    partial_combination, _ = list(vectors_to_alphas.items()).pop()

    for vector, alpha in vectors_to_alphas.items():
        partial_combination = partial_combination + (alpha * vector)

    return partial_combination


def linear_dependent[D, F](*vectors: Vector[D, F]) -> bool:
    previous = vectors[0]

    if not isinstance(previous.ring, Field):
        raise TypeError()

    field: Field[F] = previous.ring

    for current in vectors[1:]:
        previous._check_compatibility(current)

        factor = None

        for i in previous.domain:
            new_factor = (
                0
                if current(i) == field.zero()
                else field.multiplication(previous(i), field.inverse(current(i)))
            )

            if not factor:
                factor = new_factor

            if factor != new_factor:
                return False

        previous = current

    return True


def cos[D](u: Vector[D, float], v: Vector[D, float]) -> float:
    cosine = abs(u * v) / (norm(u) * norm(v))
    return max(-1, min(cosine, 1))


def ang[D](u: Vector[D, float], v: Vector[D, float]) -> float:
    return acos(cos(u, v))


def orthogonal[D](u: Vector[D, float], v: Vector[D, float]) -> bool:
    return u * v == 0


def parallel[D](u: Vector[D, float], v: Vector[D, float]) -> bool:
    return ang(u, v) == 0

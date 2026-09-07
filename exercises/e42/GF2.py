# Copyright 2013 Philip N. Klein

from __future__ import annotations

from typing import Literal, final, override

type Gf2 = One | Literal[0]
type Field = float | Gf2


@final
class One:
    def __add__(self, other: Field) -> Gf2:
        return self if other == 0 else 0

    __sub__ = __add__

    def __mul__(self, other: Field) -> Gf2:
        return 0 if other == 0 else self

    def __div__(self, other: Gf2) -> Gf2:
        if other == 0:
            raise ZeroDivisionError
        return self

    __truediv__ = __div__

    def __rdiv__(self, other: Field) -> Field:
        return other

    __rtruediv__ = __rdiv__
    __radd__ = __add__
    __rsub__ = __add__
    __rmul__ = __mul__

    # hack to ensure not (one < 1e-16) by ensuring not (one < x) for every x
    def __lt__(self, other: Gf2) -> bool:
        return False

    @override
    def __eq__(self, other: object) -> bool:
        if isinstance(other, self.__class__) or other == 0:
            return other != 0
        else:
            raise TypeError

    @override
    def __hash__(self):
        return 1

    @override
    def __str__(self) -> str:
        return "1"

    __repr__ = __str__

    def __neg__(self) -> Gf2:
        return self

    def __bool__(self) -> bool:
        return True

    @override
    def __format__(self, format_spec: str) -> str:
        return format(str(self), format_spec)


one = One()
zero = 0

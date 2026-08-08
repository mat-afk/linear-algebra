from collections.abc import Callable, Mapping
from typing import Generic, TypeVar

D = TypeVar("D")
F = TypeVar("F")

class Function(Generic[D, F]):

    def __init__(self, function: Callable[[D], F] | Mapping[D, F], default: F):

        if callable(function):
            self.__function = function
            self.domain = set()
            self.image = set()

        else:
            self.__function: Callable[[D], F] = lambda i: function.get(i, default)
            self.domain = set(function.keys())
            self.image = set(function.values())

    def __call__(self, preimage: D) -> F:
        return self.__function(preimage)

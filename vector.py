from __future__ import annotations


class Vector[D, F]:
    def __init__(self, domain: set[D] | D, function: dict[D, F]):
        if isinstance(domain, set) and not domain.issubset(function.keys()):
            raise ValueError()

        self.__domain__ = domain
        self.__function__ = function

    def __getitem__(self, key: D) -> F | None:
        if key not in self.__function__:
            return None

        return self.__function__[key]

    def __setitem__(self, key: D, value: F):
        self.__function__[key] = value

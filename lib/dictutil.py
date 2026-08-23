# Copyright 2013 Philip N. Klein

def dict2list[K, V](dct: dict[K, V], keylist: list[K]) -> list[V]:
    return [dct[key] for key in keylist]

def list2dict[K, V](L: list[V], keylist: list[K]) -> dict[K, V]:
    return {key: value for key, value in zip(keylist, L)}

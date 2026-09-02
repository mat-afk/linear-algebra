from vec import Vec
from vecutil import zero_vec


def GF2_span[D](labels: set[D], L: list[Vec[D]]) -> list[Vec[D]]:
    span = {zero_vec(labels)}

    for v in L:
        span |= {u + v for u in span}

    return list(span)

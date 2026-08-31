from vec import Vec
from vecutil import list2vec, zero_vec


def GF2_span[D](D: set[D], L: list[Vec[D]]) -> list[Vec[D]]:
    if not L:
        return [zero_vec(D)]

    n = len(L)
    d = len(D)

    span = []

    for i in range(1 << n):
        comb = [0] * d
        for v in L:
            comb = [a ^ int(b) for a, b in zip(comb, v.f.values())]
            span.append(Vec(D, {d: comb[i] for i, d in enumerate(D)}))

    return span


D = {0, 1, 2}
print(GF2_span(D, [list2vec([1, 0, 1]), list2vec([0, 1, 1])]))

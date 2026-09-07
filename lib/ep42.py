from bitutil import bits2mat, bits2str, mat2bits, noise, str2bits
from GF2 import one, zero
from mat import Mat
from matutil import coldict2mat, listlist2mat, mat2coldict
from vec import Vec
from vecutil import list2vec

G = listlist2mat(
    [
        [one, zero, one, one],
        [one, one, zero, one],
        [zero, zero, zero, one],
        [one, one, one, zero],
        [zero, zero, one, zero],
        [zero, one, zero, zero],
        [one, zero, zero, zero],
    ]
)

H = listlist2mat(
    [
        [zero, zero, zero, one, one, one, one],
        [zero, one, one, zero, zero, one, one],
        [one, zero, one, zero, one, zero, one],
    ]
)


def find_error(s: Vec[int]) -> Vec[int]:
    column_vecs = list(mat2coldict(H).values())

    return list2vec([1 if s == vec else 0 for vec in column_vecs])


def find_error_matrix(S: Mat[int, int]) -> Mat[int, int]:
    syndrome_vecs = list(mat2coldict(S).values())

    return coldict2mat([find_error(s) for s in syndrome_vecs])


def encode_with_errors(s: str, f: float) -> Mat[int, int]:
    P = bits2mat(str2bits(s))
    E = noise(P, 0.02)

    C = G * P

    return C + E


def decode_plain(C_TILDE: Mat[int, int]) -> str:
    return bits2str(mat2bits(C_TILDE))


def correct(C_TILDE: Mat[int, int]) -> Mat[int, int]:
    return C_TILDE + find_error_matrix(H * C_TILDE)


def decode(C_TILDE: Mat[int, int]) -> str:
    return decode_plain(correct(C_TILDE))

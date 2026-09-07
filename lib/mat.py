# Copyright 2013 Philip N. Klein

from __future__ import annotations

from typing import overload, override

from GF2 import Field
from vec import Vec
from vecutil import zero_vec

# Test your Mat class over R and also over GF(2).  The following tests use only R.


def getitem[R, C](M: Mat[R, C], k: tuple[R, C]) -> Field:
    """
    Returns the value of entry k in M, where k is a 2-tuple
    >>> M = Mat(({1,3,5}, {'a'}), {(1,'a'):4, (5,'a'): 2})
    >>> M[1,'a']
    4
    >>> M[3,'a']
    0
    """
    assert k[0] in M.D[0] and k[1] in M.D[1]

    return M.f.get(k, 0)


def equal[R, C](A: Mat[R, C], B: Mat[R, C]) -> bool:
    """
    Returns true iff A is equal to B.

    Consider using brackets notation A[...] and B[...] in your procedure
    to access entries of the input matrices.  This avoids some sparsity bugs.

    >>> Mat(({'a','b'}, {'A','B'}), {('a','B'):0}) == Mat(({'a','b'}, {'A','B'}), {('b','B'):0})
    True
    >>> A = Mat(({'a','b'}, {'A','B'}), {('a','B'):2, ('b','A'):1})
    >>> B = Mat(({'a','b'}, {'A','B'}), {('a','B'):2, ('b','A'):1, ('b','B'):0})
    >>> C = Mat(({'a','b'}, {'A','B'}), {('a','B'):2, ('b','A'):1, ('b','B'):5})
    >>> A == B
    True
    >>> B == A
    True
    >>> A == C
    False
    >>> C == A
    False
    >>> A == Mat(({'a','b'}, {'A','B'}), {('a','B'):2, ('b','A'):1})
    True
    """
    assert A.D == B.D

    for r in A.D[0]:
        for c in A.D[1]:
            if getitem(A, (r, c)) != getitem(B, (r, c)):
                return False

    return True


def setitem[R, C](M: Mat[R, C], k: tuple[R, C], val: Field) -> None:
    """
    Set entry k of Mat M to val, where k is a 2-tuple.
    >>> M = Mat(({'a','b','c'}, {5}), {('a', 5):3, ('b', 5):7})
    >>> M['b', 5] = 9
    >>> M['c', 5] = 13
    >>> M == Mat(({'a','b','c'}, {5}), {('a', 5):3, ('b', 5):9, ('c',5):13})
    True

    Make sure your operations work with bizarre and unordered keys.

    >>> N = Mat(({((),), 7}, {True, False}), {})
    >>> N[(7, False)] = 1
    >>> N[(((),), True)] = 2
    >>> N == Mat(({((),), 7}, {True, False}), {(7,False):1, (((),), True):2})
    True
    """
    assert k[0] in M.D[0] and k[1] in M.D[1]

    M.f[k] = val


def add[R, C](A: Mat[R, C], B: Mat[R, C]) -> Mat[R, C]:
    """
    Return the sum of Mats A and B.

    Consider using brackets notation A[...] or B[...] in your procedure
    to access entries of the input matrices.  This avoids some sparsity bugs.

    >>> A1 = Mat(({3, 6}, {'x','y'}), {(3,'x'):-2, (6,'y'):3})
    >>> A2 = Mat(({3, 6}, {'x','y'}), {(3,'y'):4})
    >>> B = Mat(({3, 6}, {'x','y'}), {(3,'x'):-2, (3,'y'):4, (6,'y'):3})
    >>> A1 + A2 == B
    True
    >>> A2 + A1 == B
    True
    >>> A1 == Mat(({3, 6}, {'x','y'}), {(3,'x'):-2, (6,'y'):3})
    True
    >>> zero = Mat(({3,6}, {'x','y'}), {})
    >>> B + zero == B
    True
    >>> C1 = Mat(({1,3}, {2,4}), {(1,2):2, (3,4):3})
    >>> C2 = Mat(({1,3}, {2,4}), {(1,4):1, (1,2):4})
    >>> D = Mat(({1,3}, {2,4}), {(1,2):6, (1,4):1, (3,4):3})
    >>> C1 + C2 == D
    True
    """
    assert A.D == B.D

    return Mat(A.D, {k: A[k] + B[k] for k in A.f})


def scalar_mul[R, C](M: Mat[R, C], x: Field) -> Mat[R, C]:
    """
    Returns the result of scaling M by x.

    >>> M = Mat(({1,3,5}, {2,4}), {(1,2):4, (5,4):2, (3,4):3})
    >>> 0*M == Mat(({1, 3, 5}, {2, 4}), {})
    True
    >>> 1*M == M
    True
    >>> 0.25*M == Mat(({1,3,5}, {2,4}), {(1,2):1.0, (5,4):0.5, (3,4):0.75})
    True
    """
    return Mat(M.D, {k: x * M[k] for k in M.f})


def transpose[R, C](M: Mat[R, C]) -> Mat[C, R]:
    """
    Returns the matrix that is the transpose of M.

    >>> M = Mat(({0,1}, {0,1}), {(0,1):3, (1,0):2, (1,1):4})
    >>> M.transpose() == Mat(({0,1}, {0,1}), {(0,1):2, (1,0):3, (1,1):4})
    True
    >>> M = Mat(({'x','y','z'}, {2,4}), {('x',4):3, ('x',2):2, ('y',4):4, ('z',4):5})
    >>> Mt = Mat(({2,4}, {'x','y','z'}), {(4,'x'):3, (2,'x'):2, (4,'y'):4, (4,'z'):5})
    >>> M.transpose() == Mt
    True
    """
    return Mat((M.D[1], M.D[0]), {(k[1], k[0]): M[k] for k in M.f})


def vector_matrix_mul[R, C](v: Vec[R], M: Mat[R, C]) -> Vec[C]:
    """
    returns the product of vector v and matrix M

    Consider using brackets notation v[...] in your procedure
    to access entries of the input vector.  This avoids some sparsity bugs.

    >>> v1 = Vec({1, 2, 3}, {1: 1, 2: 8})
    >>> M1 = Mat(({1, 2, 3}, {'a', 'b', 'c'}), {(1, 'b'): 2, (2, 'a'):-1, (3, 'a'): 1, (3, 'c'): 7})
    >>> v1*M1 == Vec({'a', 'b', 'c'},{'a': -8, 'b': 2, 'c': 0})
    True
    >>> v1 == Vec({1, 2, 3}, {1: 1, 2: 8})
    True
    >>> M1 == Mat(({1, 2, 3}, {'a', 'b', 'c'}), {(1, 'b'): 2, (2, 'a'):-1, (3, 'a'): 1, (3, 'c'): 7})
    True
    >>> v2 = Vec({'a','b'}, {})
    >>> M2 = Mat(({'a','b'}, {0, 2, 4, 6, 7}), {})
    >>> v2*M2 == Vec({0, 2, 4, 6, 7},{})
    True
    >>> v3 = Vec({'a','b'},{'a':1,'b':1})
    >>> M3 = Mat(({'a', 'b'}, {0, 1}), {('a', 1): 1, ('b', 1): 1, ('a', 0): 1, ('b', 0): 1})
    >>> v3*M3 == Vec({0, 1},{0: 2, 1: 2})
    True
    """
    rows = M.D[0]
    columns = M.D[1]

    assert rows == v.D

    u = zero_vec(columns)

    for c in columns:
        for r in rows:
            u[c] += v[r] * M[r, c]

    return u


def matrix_vector_mul[R, C](M: Mat[R, C], v: Vec[C]) -> Vec[R]:
    """
    Returns the product of matrix M and vector v.

    Consider using brackets notation v[...] in your procedure
    to access entries of the input vector.  This avoids some sparsity bugs.

    >>> N1 = Mat(({1, 3, 5, 7}, {'a', 'b'}), {(1, 'a'): -1, (1, 'b'): 2, (3, 'a'): 1, (3, 'b'):4, (7, 'a'): 3, (5, 'b'):-1})
    >>> u1 = Vec({'a', 'b'}, {'a': 1, 'b': 2})
    >>> N1*u1 == Vec({1, 3, 5, 7},{1: 3, 3: 9, 5: -2, 7: 3})
    True
    >>> N1 == Mat(({1, 3, 5, 7}, {'a', 'b'}), {(1, 'a'): -1, (1, 'b'): 2, (3, 'a'): 1, (3, 'b'):4, (7, 'a'): 3, (5, 'b'):-1})
    True
    >>> u1 == Vec({'a', 'b'}, {'a': 1, 'b': 2})
    True
    >>> N2 = Mat(({('a', 'b'), ('c', 'd')}, {1, 2, 3, 5, 8}), {})
    >>> u2 = Vec({1, 2, 3, 5, 8}, {})
    >>> N2*u2 == Vec({('a', 'b'), ('c', 'd')},{})
    True
    >>> M3 = Mat(({0,1},{'a','b'}),{(0,'a'):1, (0,'b'):1, (1,'a'):1, (1,'b'):1})
    >>> v3 = Vec({'a','b'},{'a':1,'b':1})
    >>> M3*v3 == Vec({0, 1},{0: 2, 1: 2})
    True
    """
    rows = M.D[0]
    columns = M.D[1]

    assert columns == v.D

    u = zero_vec(rows)

    for r in rows:
        for c in columns:
            u[r] += v[c] * M[r, c]

    return u


def matrix_matrix_mul[R, T, C](A: Mat[R, T], B: Mat[T, C]) -> Mat[R, C]:
    """
    Returns the result of the matrix-matrix multiplication, A*B.

    Consider using brackets notation A[...] and B[...] in your procedure
    to access entries of the input matrices.  This avoids some sparsity bugs.

    >>> A = Mat(({0,1,2}, {0,1,2}), {(1,1):4, (0,0):0, (1,2):1, (1,0):5, (0,1):3, (0,2):2})
    >>> B = Mat(({0,1,2}, {0,1,2}), {(1,0):5, (2,1):3, (1,1):2, (2,0):0, (0,0):1, (0,1):4})
    >>> A*B == Mat(({0,1,2}, {0,1,2}), {(0,0):15, (0,1):12, (1,0):25, (1,1):31})
    True
    >>> C = Mat(({0,1,2}, {'a','b'}), {(0,'a'):4, (0,'b'):-3, (1,'a'):1, (2,'a'):1, (2,'b'):-2})
    >>> D = Mat(({'a','b'}, {'x','y'}), {('a','x'):3, ('a','y'):-2, ('b','x'):4, ('b','y'):-1})
    >>> C*D == Mat(({0,1,2}, {'x','y'}), {(0,'y'):-5, (1,'x'):3, (1,'y'):-2, (2,'x'):-5})
    True
    >>> M = Mat(({0, 1}, {'a', 'c', 'b'}), {})
    >>> N = Mat(({'a', 'c', 'b'}, {(1, 1), (2, 2)}), {})
    >>> M*N == Mat(({0,1}, {(1,1), (2,2)}), {})
    True
    >>> E = Mat(({'a','b'},{'A','B'}), {('a','A'):1,('a','B'):2,('b','A'):3,('b','B'):4})
    >>> F = Mat(({'A','B'},{'c','d'}),{('A','d'):5})
    >>> E*F == Mat(({'a', 'b'}, {'d', 'c'}), {('b', 'd'): 15, ('a', 'd'): 5})
    True
    >>> F.transpose()*E.transpose() == Mat(({'d', 'c'}, {'a', 'b'}), {('d', 'b'): 15, ('d', 'a'): 5})
    True
    """
    rowsA = A.D[0]
    columnsA = A.D[1]
    rowsB = B.D[0]
    columnsB = B.D[1]

    assert rowsB == columnsA

    M = Mat((rowsA, columnsB), {(r, c): 0 for r in rowsA for c in columnsB})

    for rA in rowsA:
        for cB in columnsB:
            for t in columnsA:
                M[rA, cB] += A[rA, t] * B[t, cB]

    return M


class Mat[R, C]:
    def __init__(
        self, labels: tuple[set[R], set[C]], function: dict[tuple[R, C], Field]
    ):
        assert isinstance(labels, tuple)
        assert isinstance(labels[0], set) and isinstance(labels[1], set)
        assert isinstance(function, dict)
        self.D: tuple[set[R], set[C]] = labels
        self.f: dict[tuple[R, C], Field] = function

    def __getitem__(self, key: tuple[R, C]) -> Field:
        return getitem(self, key)

    def __setitem__(self, key: tuple[R, C], val: Field) -> None:
        setitem(self, key, val)

    def transpose(self) -> Mat[C, R]:
        return transpose(self)

    def __neg__(self) -> Mat[R, C]:
        return (-1) * self

    @overload
    def __mul__[T](self, other: Mat[C, T]) -> Mat[R, C]: ...

    @overload
    def __mul__(self, other: Vec[C]) -> Vec[R]: ...

    @overload
    def __mul__(self, other: Field) -> Mat[R, C]: ...

    def __mul__[T](
        self, other: Mat[C, T] | Vec[C] | Field
    ) -> Mat[R, T] | Vec[R] | Mat[R, C]:
        if isinstance(other, Mat):
            return matrix_matrix_mul(self, other)
        elif isinstance(other, Vec):
            return matrix_vector_mul(self, other)
        else:
            return scalar_mul(self, other)
            # this will only be used if other is scalar (or not-supported). mat and vec both have __mul__ implemented

    @overload
    def __rmul__(self, other: Vec[R]) -> Vec[C]: ...

    @overload
    def __rmul__(self, other: float) -> Mat[R, C]: ...

    def __rmul__(self, other: Vec[R] | Field) -> Vec[C] | Mat[R, C]:
        if isinstance(other, Vec):
            return vector_matrix_mul(other, self)

        # Assume scalar
        return scalar_mul(self, other)

    def __add__(self, other: Mat[R, C]) -> Mat[R, C]:
        return add(self, other)

    def __radd__(self, other: float) -> Mat[R, C] | None:
        "Hack to allow sum(...) to work with matrices"
        if other == 0:
            return self

    def __sub__(self, other: Mat[R, C]) -> Mat[R, C]:
        return self + (-other)

    @override
    def __eq__(self, value: object, /) -> bool:
        if not isinstance(value, Mat):
            return False

        other: Mat[R, C] = value
        return equal(self, other)

    def copy(self) -> Mat[R, C]:
        return Mat(self.D, self.f.copy())

    @override
    def __str__(self, rows: list[R] | None = None, cols: list[C] | None = None) -> str:
        "string representation for print()"
        if rows == None:
            rows = sorted(self.D[0], key=repr)
        if cols == None:
            cols = sorted(self.D[1], key=repr)
        separator = " | "
        numdec = 3
        pre = 1 + max([len(str(r)) for r in rows])
        colw = {
            col: (
                1
                + max(
                    [len(str(col))]
                    + [
                        len("{0:.{1}G}".format(self[row, col], numdec))
                        if isinstance(self[row, col], float)
                        else len(str(self[row, col]))
                        for row in rows
                    ]
                )
            )
            for col in cols
        }
        s1 = " " * (1 + pre + len(separator))
        s2 = "".join(["{0:>{1}}".format(str(c), colw[c]) for c in cols])
        s3 = " " * (pre + len(separator)) + "-" * (sum(list(colw.values())) + 1)
        s4 = "".join(
            [
                "{0:>{1}} {2}".format(str(r), pre, separator)
                + "".join(
                    [
                        "{0:>{1}.{2}G}".format(self[r, c], colw[c], numdec)
                        if isinstance(self[r, c], float)
                        else "{0:>{1}}".format(self[r, c], colw[c])
                        for c in cols
                    ]
                )
                + "\n"
                for r in rows
            ]
        )
        return "\n" + s1 + s2 + "\n" + s3 + "\n" + s4

    def pp(self, rows: list[R], cols: list[C]) -> None:
        print(self.__str__(rows, cols))

    @override
    def __repr__(self) -> str:
        "evaluatable representation"
        return "Mat(" + str(self.D) + ", " + str(self.f) + ")"

    def __iter__(self):
        raise TypeError(f"{self.__class__.__name__!r} object is not iterable")

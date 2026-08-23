# Copyright 2013 Philip N. Klein


from __future__ import annotations

from typing import override


def getitem[D](v: Vec[D], k: D) -> complex:
    """
    Return the value of entry k in v.
    Be sure getitem(v,k) returns 0 if k is not represented in v.f.

    >>> v = Vec({'a','b','c', 'd'},{'a':2,'c':1,'d':3})
    >>> v['d']
    3
    >>> v['b']
    0
    """
    assert k in v.D

    return v.f.get(k, 0)


def setitem[D, F](v: Vec[D], k: D, val: complex) -> None:
    """
    Set the element of v with label d to be val.
    setitem(v,d,val) should set the value for key d even if d
    is not previously represented in v.f, and even if val is 0.

    >>> v = Vec({'a', 'b', 'c'}, {'b':0})
    >>> v['b'] = 5
    >>> v['b']
    5
    >>> v['a'] = 1
    >>> v['a']
    1
    >>> v['a'] = 0
    >>> v['a']
    0
    """
    assert k in v.D

    v.f[k] = val


def equal[D](u: Vec[D], v: Vec[D]) -> bool:
    """
    Return true iff u is equal to v.
    Because of sparse representation, it is not enough to compare dictionaries

    Consider using brackets notation u[...] and v[...] in your procedure
    to access entries of the input vectors.  This avoids some sparsity bugs.

    >>> Vec({'a', 'b', 'c'}, {'a':0}) == Vec({'a', 'b', 'c'}, {'b':0})
    True
    >>> Vec({'a', 'b', 'c'}, {'a': 0}) == Vec({'a', 'b', 'c'}, {})
    True
    >>> Vec({'a', 'b', 'c'}, {}) == Vec({'a', 'b', 'c'}, {'a': 0})
    True

    Be sure that equal(u, v) checks equalities for all keys from u.f and v.f even if
    some keys in u.f do not exist in v.f (or vice versa)

    >>> Vec({'x','y','z'},{'y':1,'x':2}) == Vec({'x','y','z'},{'y':1,'z':0})
    False
    >>> Vec({'a','b','c'}, {'a':0,'c':1}) == Vec({'a','b','c'}, {'a':0,'c':1,'b':4})
    False
    >>> Vec({'a','b','c'}, {'a':0,'c':1,'b':4}) == Vec({'a','b','c'}, {'a':0,'c':1})
    False

    The keys matter:
    >>> Vec({'a','b'},{'a':1}) == Vec({'a','b'},{'b':1})
    False

    The values matter:
    >>> Vec({'a','b'},{'a':1}) == Vec({'a','b'},{'a':2})
    False
    """
    assert isinstance(v, Vec)
    assert u.D == v.D

    for key in u.D:
        if u[key] != v[key]:
            return False

    return True


def add[D](u: Vec[D], v: Vec[D]) -> Vec[D]:
    """
    Returns the sum of the two vectors.

    Consider using brackets notation u[...] and v[...] in your procedure
    to access entries of the input vectors.  This avoids some sparsity bugs.

    Do not seek to create more sparsity than exists in the two input vectors.
    Doing so will unnecessarily complicate your code and will hurt performance.

    Make sure to add together values for all keys from u.f and v.f even if some keys in u.f do not
    exist in v.f (or vice versa)

    >>> a = Vec({'a','e','i','o','u'}, {'a':0,'e':1,'i':2})
    >>> b = Vec({'a','e','i','o','u'}, {'o':4,'u':7})
    >>> c = Vec({'a','e','i','o','u'}, {'a':0,'e':1,'i':2,'o':4,'u':7})
    >>> a + b == c
    True
    >>> a == Vec({'a','e','i','o','u'}, {'a':0,'e':1,'i':2})
    True
    >>> b == Vec({'a','e','i','o','u'}, {'o':4,'u':7})
    True
    >>> d = Vec({'x','y','z'}, {'x':2,'y':1})
    >>> e = Vec({'x','y','z'}, {'z':4,'y':-1})
    >>> f = Vec({'x','y','z'}, {'x':2,'y':0,'z':4})
    >>> d + e == f
    True
    >>> d == Vec({'x','y','z'}, {'x':2,'y':1})
    True
    >>> e == Vec({'x','y','z'}, {'z':4,'y':-1})
    True
    >>> b + Vec({'a','e','i','o','u'}, {}) == b
    True
    """
    assert u.D == v.D

    return Vec(u.D, {key: u[key] + v[key] for key in u.D})


def dot[D](u: Vec[D], v: Vec[D]) -> complex:
    """
    Returns the dot product of the two vectors.

    Consider using brackets notation u[...] and v[...] in your procedure
    to access entries of the input vectors.  This avoids some sparsity bugs.

    >>> u1 = Vec({'a','b'}, {'a':1, 'b':2})
    >>> u2 = Vec({'a','b'}, {'b':2, 'a':1})
    >>> u1*u2
    5
    >>> u1 == Vec({'a','b'}, {'a':1, 'b':2})
    True
    >>> u2 == Vec({'a','b'}, {'b':2, 'a':1})
    True
    >>> v1 = Vec({'p','q','r','s'}, {'p':2,'s':3,'q':-1,'r':0})
    >>> v2 = Vec({'p','q','r','s'}, {'p':-2,'r':5})
    >>> v1*v2
    -4
    >>> w1 = Vec({'a','b','c'}, {'a':2,'b':3,'c':4})
    >>> w2 = Vec({'a','b','c'}, {'a':12,'b':8,'c':6})
    >>> w1*w2
    72

    The pairwise products should not be collected in a set before summing
    because a set eliminates duplicates
    >>> v1 = Vec({1, 2}, {1 : 3, 2 : 6})
    >>> v2 = Vec({1, 2}, {1 : 2, 2 : 1})
    >>> v1 * v2
    12
    """
    assert u.D == v.D

    return sum([u[key] * v[key] for key in u.D])


def scalar_mul[D](v: Vec[D], alpha: complex) -> Vec[D]:
    """
    Returns the scalar-vector product alpha times v.

    Consider using brackets notation v[...] in your procedure
    to access entries of the input vector.  This avoids some sparsity bugs.

    >>> zero = Vec({'x','y','z','w'}, {})
    >>> u = Vec({'x','y','z','w'},{'x':1,'y':2,'z':3,'w':4})
    >>> 0*u == zero
    True
    >>> 1*u == u
    True
    >>> 0.5*u == Vec({'x','y','z','w'},{'x':0.5,'y':1,'z':1.5,'w':2})
    True
    >>> u == Vec({'x','y','z','w'},{'x':1,'y':2,'z':3,'w':4})
    True
    """

    return Vec(v.D, {key: v[key] * alpha for key in v.D})


def neg[D](v: Vec[D]) -> Vec[D]:
    """
    Returns the negation of a vector.

    Consider using brackets notation v[...] in your procedure
    to access entries of the input vector.  This avoids some sparsity bugs.

    >>> u = Vec({1,3,5,7},{1:1,3:2,5:3,7:4})
    >>> -u
    Vec({1, 3, 5, 7},{1: -1, 3: -2, 5: -3, 7: -4})
    >>> u == Vec({1,3,5,7},{1:1,3:2,5:3,7:4})
    True
    >>> -Vec({'a','b','c'}, {'a':1}) == Vec({'a','b','c'}, {'a':-1})
    True
    """

    return Vec(v.D, {key: -v[key] for key in v.D})


class Vec[D]:
    """
    A vector has two fields: \n\n
    D - the domain (a set) \n
    f - a dictionary mapping (some) domain elements to field elements. Elements of D not appearing in f are implicitly mapped to zero
    """

    def __init__(self, labels: set[D], function: dict[D, complex]):
        assert isinstance(labels, set)
        assert isinstance(function, dict)
        self.D: set[D] = labels
        self.f: dict[D, complex] = function

    def __getitem__(self, key: D) -> complex:
        return getitem(self, key)

    def __setitem__(self, key: D, value: complex) -> None:
        setitem(self, key, value)

    def __neg__(self) -> Vec[D]:
        return neg(self)

    def __rmul__(self, scalar: complex) -> Vec[D]:
        return scalar_mul(self, scalar)

    def __mul__(self, other: Vec[D]) -> complex:
        # If other is a vector, returns the dot product of self and other
        return dot(self, other)

    def __truediv__(self, other: complex) -> Vec[D]:  # Scalar division
        return (1 / other) * self

    def __add__(self, other: Vec[D]) -> Vec[D]:
        return add(self, other)

    def __radd__(self, other: complex) -> Vec[D] | None:
        "Hack to allow sum(...) to work with vectors"
        if other == 0:
            return self

    def __sub__(self, other: Vec[D]):
        "Returns a vector which is the difference of a and b."
        return self + (-other)

    @override
    def __eq__(self, value: object, /) -> bool:
        if not isinstance(value, Vec):
            return False

        other: Vec[D] = value
        return equal(self, other)

    def is_almost_zero(self) -> bool:
        s = 0
        for x in self.f.values():
            if isinstance(x, (int, float)):
                s += x * x
            else:
                y = abs(x)
                s += y * y

        return s < 1e-20

    @override
    def __str__(self) -> str:
        "pretty-printing"
        D_list = sorted(self.D, key=repr)
        numdec = 3
        wd = dict(
            [
                (k, (1 + max(len(str(k)), len("{0:.{1}G}".format(self[k], numdec)))))
                if isinstance(self[k], complex)
                else (k, (1 + max(len(str(k)), len(str(self[k])))))
                for k in D_list
            ]
        )
        s1 = "".join(["{0:>{1}}".format(str(k), wd[k]) for k in D_list])
        s2 = "".join(
            [
                "{0:>{1}.{2}G}".format(self[k], wd[k], numdec)
                if isinstance(self[k], complex)
                else "{0:>{1}}".format(self[k], wd[k])
                for k in D_list
            ]
        )
        return "\n" + s1 + "\n" + "-" * sum(wd.values()) + "\n" + s2

    @override
    def __hash__(self) -> int:
        "Here we pretend Vecs are immutable so we can form sets of them"
        h = hash(frozenset(self.D))
        for _, v in sorted(self.f.items(), key=lambda x: repr(x[0])):
            if v != 0:
                h = hash((h, hash(v)))
        return h

    @override
    def __repr__(self) -> str:
        return "Vec(" + str(self.D) + "," + str(self.f) + ")"

    def copy(self):
        "Don't make a new copy of the domain D"
        return Vec(self.D, self.f.copy())

    def __iter__(self):
        raise TypeError(f"{self.__class__.__name__} object is not iterable")

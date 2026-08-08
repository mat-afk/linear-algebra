from field import R
from vector import Vector


def vector(elements: set[float]) -> Vector[int, float]:
    return Vector(R, {i: element for i, element in zip(range(len(elements)), elements)})

u = vector({2, 3, 4, 5})
print(u)

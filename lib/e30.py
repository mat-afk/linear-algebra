from e22 import GF2_span
from GF2 import one
from mat import Mat
from matutil import coldict2mat, mat2coldict
from vec import Vec


def button_vectors(n: int):
    D = {(i, j) for i in range(n) for j in range(n)}

    vecdict = {
        (i, j): Vec(
            D,
            dict(
                [((x, j), one) for x in range(max(i - 1, 0), min(i + 2, n))]
                + [((i, y), one) for y in range(max(j - 1, 0), min(j + 2, n))]
            ),
        )
        for (i, j) in D
    }

    return vecdict


def column_space[D](A: Mat[D, D]) -> list[Vec[D]]:
    columns_vectors: list[Vec[D]] = list(mat2coldict(A).values())
    columns = A.D[1]

    return GF2_span(columns, columns_vectors)


n = 4
B = coldict2mat(button_vectors(n))

button_space = len(column_space(B))
number_of_configurations = 2 ** (n * n)

has_solution = button_space == number_of_configurations

print(f"For n = {n}:")
print(f"Button space: {button_space}")
print(f"All configuration: {number_of_configurations}")
print(
    "Has solution!" if has_solution else "Does not has solution for all configurations."
)

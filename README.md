# Linear Algebra I — MAT0122

This repository collects written solutions and computational experiments for **MAT0122 — Linear Algebra I**, taught at the Institute of Mathematics, Statistics and Computer Science (IME) of the University of São Paulo (USP).

Its purpose is to connect rigorous mathematical arguments with concrete implementations. The assignments range from proofs about vector spaces, bases, orthogonality, and least squares to computer-science applications such as **Lights Out**, graph cuts, and Hamming error-correcting codes. Each assignment directory contains an English README summarizing the problem and its solution; the full solution reports are written in Portuguese.

## Course overview

MAT0122 is a semester-long, 60-hour course whose official goal is to introduce real vector spaces and linear transformations, together with applications of diagonalizable operators. Its syllabus covers:

1. **Vector spaces:** definitions, subspaces, linear dependence, bases, and dimension.
2. **Matrix computation:** matrix algebra, determinants, and linear systems.
3. **Linear transformations:** matrix representations, kernel, image, and rank.
4. **Inner-product spaces:** inner products, norms, orthogonality, Gram–Schmidt orthogonalization, orthogonal complements, and projections.
5. **Eigenvalues and eigenvectors.**

The referenced course offering also develops computational applications and works over both the real numbers and **GF(2)**, with occasional use of complex numbers and other finite fields. This perspective motivates the mixture of proofs and Python code in this repository.

The main textbook is Philip N. Klein's [*Coding the Matrix: Linear Algebra through Computer Science Applications*](https://codingthematrix.com/) (Newtonian Press, 2013), which presents linear algebra through computer-science applications.

## Repository layout

- `assignments/`: solution reports, assignment-specific code, and concise English summaries.
- `assignments/solution.tex`: template for new solution reports.
- `lib/`: reusable vector, matrix, finite-field, and assignment-support code.
- `etc/`: additional algebraic experiments.
- `open.sh`: helper for opening an assignment's compiled PDF report.

## Assignments

| Assignment | Topic |
| --- | --- |
| [E20](assignments/e20/) | Linear combinations and matrix–vector products |
| [E30](assignments/e30/) | Solvability of Lights Out over GF(2) |
| [E42](assignments/e42/) | Hamming encoding, decoding, and error correction |
| [E45](assignments/e45/) | Linear independence of Hadamard-matrix columns |
| [E59](assignments/e59/) | Cycle, cocycle, and cut spaces of graphs |
| [E66](assignments/e66/) | Field-dependent linear independence of cycle vectors |
| [E70](assignments/e70/) | Equivalent characterizations of a basis |
| [E77](assignments/e77/) | Equivalence of the Grow and Shrink basis algorithms |
| [E109](assignments/e109/) | A bound for even-intersection set families |
| [E128](assignments/e128/) | Orthogonal projection onto a line |
| [E143](assignments/e143/) | Projection using an orthonormal basis |
| [E150](assignments/e150/) | The normal-equation solution to least squares |

## Usage

Open a compiled solution report from the repository root with:

```sh
./open.sh e20
```

To rebuild a report, run a LaTeX compiler such as `pdflatex` on its `main.tex`. The E30 computational experiment uses Python 3.12 or newer because of its generic-type syntax; E42 includes its own test client and demonstration script.

## References

- [Official MAT0122 syllabus — Jupiterweb/USP](https://uspdigital.usp.br/jupiterweb/obterDisciplina?nomdis=&sgldis=MAT0122)
- [MAT0122 course page — Yoshiharu Kohayakawa, 2025/II](https://users.ime.usp.br/~yoshi/2025ii/mat0122/html/)
- [Course bibliography](https://users.ime.usp.br/~yoshi/2025ii/mat0122/html/biblio.html)

## License

This project is distributed under the [GNU General Public License v3.0](LICENSE).

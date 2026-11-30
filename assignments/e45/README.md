# E45 — Linear independence of Hadamard-matrix columns

## Problem

Consider the Hadamard matrices defined by

$$
H_1=\begin{bmatrix}1&1\\1&-1\end{bmatrix},
\qquad H_n=H_1\otimes H_{n-1}.
$$

Prove that every vector has a unique representation as a linear combination of the columns of $H_n$. Since $H_n$ is square, this amounts to proving that its $N=2^n$ columns are linearly independent.

## Solution

The proof uses induction on $n$. For $n=1$, a zero combination of the two columns gives equations $\alpha+\beta=0$ and $\alpha-\beta=0$, whose only solution is $\alpha=\beta=0$.

For the induction step, let $\mathbf{w}_1,\ldots,\mathbf{w}_M$ be the independent columns of $H_{n-1}$. The block form

$$
H_n=\begin{bmatrix}
H_{n-1}&H_{n-1}\\
H_{n-1}&-H_{n-1}
\end{bmatrix}
$$

turns a zero combination of the columns of $H_n$ into

$$
\sum_i(\alpha_i+\beta_i)\mathbf{w}_i=\mathbf{0},
\qquad
\sum_i(\alpha_i-\beta_i)\mathbf{w}_i=\mathbf{0}.
$$

The induction hypothesis forces $\alpha_i+\beta_i=\alpha_i-\beta_i=0$ for every $i$, hence all coefficients vanish. Therefore the columns of $H_n$ are independent and coordinates in this basis are unique.

## Files

- [main.tex](main.tex): complete induction argument.
- [main.pdf](main.pdf): compiled solution report.

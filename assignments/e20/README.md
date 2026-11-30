# E20 — Linear combinations and matrix–vector products

## Problem

Let $\mathbf{v}_0,\ldots,\mathbf{v}_{m-1}$ be vectors over a field $\mathbb{F}$, and define

$$
\mathbf{u}_j=\sum_{0\leq i<m}\alpha_{ij}\mathbf{v}_i,
\qquad 0\leq j<n.
$$

Given a linear combination $\mathbf{w}=\sum_j\beta_j\mathbf{u}_j$, show that $\mathbf{w}$ is also a linear combination of the original vectors $\mathbf{v}_i$. More specifically, express its coefficients as $\gamma_i=\boldsymbol{\alpha}_i\cdot\boldsymbol{\beta}$, where $\boldsymbol{\alpha}_i$ is row $i$ of the coefficient matrix $A=(\alpha_{ij})$.

## Solution

The proof first establishes two matrix–vector identities used from E19:

- the $i$-th entry of $A\boldsymbol{\beta}$ is the dot product $\boldsymbol{\alpha}_i\cdot\boldsymbol{\beta}$;
- multiplying a matrix by a coefficient vector produces the corresponding linear combination of its columns.

Substituting the definition of each $\mathbf{u}_j$ into $\mathbf{w}$ and interchanging the finite sums gives

$$
\mathbf{w}
=\sum_i\left(\sum_j\alpha_{ij}\beta_j\right)\mathbf{v}_i
=\sum_i\gamma_i\mathbf{v}_i.
$$

Thus $\gamma_i=\sum_j\alpha_{ij}\beta_j=\boldsymbol{\alpha}_i\cdot\boldsymbol{\beta}$; equivalently, $\boldsymbol{\gamma}=A\boldsymbol{\beta}$.

## Files

- [main.tex](main.tex): complete derivation.
- [main.pdf](main.pdf): compiled solution report.

# E143 — Projection using an orthonormal basis

## Problem

Let $\mathbf{v}_1,\ldots,\mathbf{v}_n\in\mathbb{R}^m$ be linearly independent, let $V$ be their span, and let

$$
Q=[\mathbf{q}_1\mid\cdots\mid\mathbf{q}_n]
$$

be the matrix from E142 whose columns form an orthonormal basis of $V$, so that $Q^{\mathsf T}Q=I_n$. Prove that the orthogonal projection of any $\mathbf{b}\in\mathbb{R}^m$ onto $V$ is

$$
\mathbf{b}^{\parallel V}=QQ^{\mathsf T}\mathbf{b}.
$$

## Solution

Expanding the matrix product as a sum of outer products gives

$$
QQ^{\mathsf T}=\sum_{i=1}^n\mathbf{q}_i\mathbf{q}_i^{\mathsf T},
\qquad
QQ^{\mathsf T}\mathbf{b}
=\sum_{i=1}^n(\mathbf{q}_i^{\mathsf T}\mathbf{b})\mathbf{q}_i.
$$

This vector belongs to $V$ because it is a linear combination of the $\mathbf{q}_i$. It remains to verify that the residual $\mathbf{b}-QQ^{\mathsf T}\mathbf{b}$ is orthogonal to $V$.

For every basis vector $\mathbf{q}_j$, orthonormality eliminates all terms except the $j$-th one:

$$
\mathbf{q}_j^{\mathsf T}(\mathbf{b}-QQ^{\mathsf T}\mathbf{b})
=\mathbf{q}_j^{\mathsf T}\mathbf{b}-\mathbf{q}_j^{\mathsf T}\mathbf{b}=0.
$$

The residual is therefore orthogonal to every vector in $V$. By the unique decomposition $\mathbf{b}=\mathbf{b}^{\parallel V}+\mathbf{b}^{\perp V}$, the parallel component must be $QQ^{\mathsf T}\mathbf{b}$.

## Files

- [main.tex](main.tex): full projection and orthogonality derivation.
- [main.pdf](main.pdf): compiled solution report.
